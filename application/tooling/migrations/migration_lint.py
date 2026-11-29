"""Conservative literal-SQL/metadata migration lint. Static checks are not SQL or rollout proof."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import foundation_sql

PROTECTED = frozenset({
    'agent_float_ledger_entries', 'pending_reversals', 'external_transaction_refs',
    'audit_events', 'transaction_state_events', 'deposit_customization_metadata',
    'inbound_provider_callbacks', 'tenant_features_history', 'emergency_controls_history',
    # Additional immutable history/evidence owners in database/02, including CHG-0007.
    'tenant_settings_history', 'agent_payment_account_versions', 'debt_write_off_case_notes',
    'obligation_evaluation_runs', 'statement_day_windows', 'report_captures',
    'report_capture_rows', 'statement_artifacts', 'statement_revision_notices',
})
PHASES = {'EXPAND', 'TOLERATE', 'ENABLE', 'CONTRACT'}
MIGRATION_ID = re.compile(r'\d{4}_\d{2}_\d{2}_\d{6}_(expand|tolerate|enable|contract)_[a-z0-9_]+')
IDENT = r'[a-z_][a-z0-9_]*'
QNAME = IDENT + r'(?:\.' + IDENT + r')?'
SCALAR_TYPE = (r'(?:bigint|integer|int|smallint|boolean|text|uuid|jsonb|date|timestamptz'
               r'|inet|timestamp(?: with(?:out)? time zone)?'
               r'|(?:numeric|decimal)(?: \( [1-9][0-9]* , [0-9]+ \))?'
               r'|(?:varchar|char|character varying)(?: \( [1-9][0-9]* \))?)')
CONSTANT = r'(?:<literal>|null|true|false|(?:- )?[0-9]+(?:\.[0-9]+)?)'


def php_wrapper(stem: str, transactional: bool = True, sql: str = '') -> str:
    if not re.fullmatch(r'[a-z0-9_]+', stem):
        raise ValueError('Unsafe migration stem')
    boolean = 'true' if transactional else 'false'
    migration = MIGRATION_ID.fullmatch(stem)
    db_import = '\nuse Illuminate\\Support\\Facades\\DB;'
    action = 'DB::unprepared($sql);'
    if migration and migration[1] in ('tolerate', 'enable'):
        if split_statements(lex(sql)):
            raise ValueError('A metadata-only rollout gate cannot contain SQL statements')
        digest = hashlib.sha256(sql.encode('utf-8')).hexdigest()
        db_import = ''
        action = f"""if (hash('sha256', $sql) !== '{digest}') {{
            throw new RuntimeException('Metadata-only migration companion digest differs.');
        }}"""
    return f'''<?php

declare(strict_types=1);

use Illuminate\\Database\\Migrations\\Migration;{db_import}

return new class extends Migration
{{
    public $withinTransaction = {boolean};

    public function up(): void
    {{
        $sql = file_get_contents(__DIR__ . '/sql/{stem}.sql');
        if ($sql === false) {{
            throw new RuntimeException('Missing immutable migration SQL companion.');
        }}
        {action}
    }}

    public function down(): void
    {{
        throw new LogicException('Forward-only migration; recover with a new reviewed migration.');
    }}
}};
'''


def lex(sql: str) -> list[str]:
    """Normalize simple identifiers; retain standard string literals, discard actual comments."""
    tokens = []; i = 0
    while i < len(sql):
        if sql[i].isspace(): i += 1; continue
        if sql.startswith('--', i):
            end = sql.find('\n', i); i = len(sql) if end < 0 else end + 1; continue
        if sql.startswith('/*', i):
            depth = 1; i += 2
            while i < len(sql) and depth:
                if sql.startswith('/*', i): depth += 1; i += 2
                elif sql.startswith('*/', i): depth -= 1; i += 2
                else: i += 1
            if depth: raise ValueError('Unterminated SQL comment')
            continue
        if sql[i] in "'\"":
            quote = sql[i]; start = i; i += 1; text = ''
            while i < len(sql):
                if sql[i] == '\\': raise ValueError('Backslash string escapes unsupported; use standard SQL literals')
                if sql[i] == quote:
                    if i + 1 < len(sql) and sql[i+1] == quote: text += quote; i += 2; continue
                    i += 1; break
                text += sql[i]; i += 1
            else: raise ValueError('Unterminated SQL quoted token')
            if quote == '"':
                if not re.fullmatch(IDENT, text.lower()): raise ValueError('Only simple quoted SQL identifiers supported')
                tokens.append(text.lower())
            else: tokens.append(sql[start:i])
            continue
        match = re.match(r'[A-Za-z_][A-Za-z_0-9]*|[0-9]+|::|<=|>=|<>|!=|[(),.;=+*/<>\-\[\]]', sql[i:])
        if not match: raise ValueError(f'Unsupported SQL token at character {i}; dynamic/dollar SQL is forbidden')
        tokens.append(match[0].lower()); i += len(match[0])
    return tokens


def normalized(tokens: list[str]) -> str:
    # String contents cannot become commands or type names during static inspection.
    return ' '.join('<literal>' if t.startswith("'") else t for t in tokens).replace(' . ', '.')


def split_statements(tokens: list[str]) -> list[list[str]]:
    statements = []; current = []
    for token in tokens:
        if token == ';':
            if current: statements.append(current); current = []
        else: current.append(token)
    if current: raise ValueError('Every SQL statement must end with a semicolon')
    return statements


def protected(table: str) -> bool:
    name = table.rsplit('.', 1)[-1]
    return name in PROTECTED or '_snapshot' in name


def lint(sql: str, metadata: dict, php: str | None = None) -> list[dict]:
    errors = []
    def reject(rule, detail): errors.append({'rule': rule, 'detail': detail})
    def marker(value): return isinstance(value, str) and bool(value.strip())
    if not isinstance(metadata, dict): return [{'rule':'MIG000','detail':'Metadata must be an object'}]
    phase = metadata.get('phase'); stem = metadata.get('migration_id', '')
    containers=('idempotency','rollback','compatibility','tables','indexes','contract','backfills','constraint_guards','validation_evidence','not_null_validation')
    if any(key in metadata and not isinstance(metadata[key],dict) for key in containers):
        return [{'rule':'MIG000','detail':'Metadata policy, table and evidence groups must be objects'}]
    if any(not isinstance(row,dict) for group in ('tables','indexes','backfills','not_null_validation') for row in metadata.get(group,{}).values()):
        return [{'rule':'MIG000','detail':'Per-table/index/backfill validation records must be objects'}]
    if type(metadata.get('schema_version')) is not int or metadata.get('schema_version') != 1 or not isinstance(phase,str) or phase not in PHASES or not isinstance(stem,str) or not (migration := MIGRATION_ID.fullmatch(stem)):
        reject('MIG000', 'Versioned metadata and a phase-named Laravel migration ID are mandatory')
    elif migration[1] != phase.lower():
        reject('MIG000', 'Filename phase and metadata phase differ')
    if metadata.get('sql_sha256') != hashlib.sha256(sql.encode('utf-8')).hexdigest(): reject('MIG000', 'SQL companion hash differs')
    if not marker(metadata.get('logical_change')): reject('MIG000','One named logical change is required')
    transactional = metadata.get('transactional')
    if not isinstance(transactional, bool): reject('MIG000','transactional must be a boolean')
    retry = metadata.get('idempotency', {})
    if retry.get('retry_safe') is not True or not marker(retry.get('strategy')): reject('MIG000','Retry safety and strategy must be explicit')
    rollback = metadata.get('rollback', {})
    if rollback.get('strategy') != 'forward_only' or not marker(rollback.get('previous_binary_compatibility')):
        reject('MIG010','Forward-only recovery and previous-binary compatibility explanation are mandatory')
    compatibility = metadata.get('compatibility', {})
    if compatibility.get('queue_payloads') not in ('UNCHANGED','N_AND_N_MINUS_1'):
        reject('MIG010','Queue overlap compatibility must be explicit')
    if not marker(compatibility.get('old_reader_behavior')): reject('MIG010','Old readers must be explicitly accounted for')
    try:
        statements = split_statements(lex(sql))
        if php is not None and (not isinstance(stem,str) or php.replace('\r\n','\n').strip() != php_wrapper(stem, transactional is True, sql).strip()):
            reject('MIG000','PHP must exactly match the thin literal-companion/forward-only wrapper; dynamic/unclassified execution rejected')
    except ValueError as exc: reject('MIG000',str(exc)); return errors
    if phase in ('TOLERATE','ENABLE') and statements:
        reject('MIG000','This linter supports TOLERATE/ENABLE as metadata-only rollout gates, not SQL migrations')
    if phase in ('EXPAND', 'CONTRACT') and not statements:
        reject('MIG000', f'{phase} must contain a supported schema change')
    if phase == 'ENABLE' and not marker(metadata.get('tolerate_fleet_evidence')):
        reject('MIG010','ENABLE needs fleet-wide web/worker TOLERATE evidence reference')
    tables = metadata.get('tables', {})
    declared_creates = {match[1] for tokens in statements
                        if (match := re.match(r'create table if not exists ('+QNAME+r') \(', normalized(tokens)))}
    def size(table):
        info = tables.get(table, {})
        if info.get('size') not in ('new','small','large') or not marker(info.get('size_evidence')):
            reject('MIG000',f'{table}: explicit table size and its provenance required'); return 'unknown'
        if info['size'] == 'new' and table not in declared_creates:
            reject('MIG000',f'{table}: new size requires CREATE TABLE in this migration; cannot bypass existing-table controls')
            return 'unknown'
        return info['size']
    def contract():
        gate = metadata.get('contract', {})
        nums = [gate.get(key) for key in ('enabled_release_sequence','fully_deployed_release_sequence','current_release_sequence')]
        if phase != 'CONTRACT' or any(type(n) is not int for n in nums) or not (nums[0] < nums[1] < nums[2]):
            reject('MIG005','CONTRACT must lag ENABLE by an intervening fully deployed release')
        if gate.get('zero_old_shape_reads_writes') is not True or not marker(gate.get('telemetry_evidence')) or not marker(gate.get('fully_deployed_evidence')):
            reject('MIG005','CONTRACT requires zero-old-shape telemetry and fully deployed evidence references')
    def backfill(table, column):
        plan = metadata.get('backfills', {}).get(f'{table}.{column}', {})
        if not marker(plan.get('nullable_expand_migration')) or plan.get('verified_complete') is not True or not marker(plan.get('completion_evidence')):
            reject('MIG006',f'{table}.{column}: nullable EXPAND and verified backfill evidence required')
    for key, plan in metadata.get('backfills', {}).items():
        if plan.get('execution') != 'OUTSIDE_DEPLOY' or type(plan.get('batch_size')) is not int or plan.get('batch_size',0) < 1 or plan.get('idempotent') is not True or plan.get('resumable') is not True or not marker(plan.get('command')) or not marker(plan.get('progress_table')):
            reject('MIG009',f'{key}: backfill must be bounded, resumable, idempotent, progress-tracked and outside deploy')
    if phase == 'CONTRACT': contract()
    added_constraints = set(); validated_constraints = set()
    for tokens in statements:
        text = normalized(tokens)
        # Only the concrete, reviewed Foundation bodies/triggers/privileges are
        # admitted; literal contents are compared, never erased for this check.
        if any(tokens == lex(candidate)[:-1] for candidate in foundation_sql.exact_statements()):
            if phase != 'EXPAND' or transactional is not True:
                reject('MIG000', 'Foundation guards/grants require transactional EXPAND')
            continue
        # The supported expression subset cannot invoke arbitrary user/builtin functions.
        # This is deliberately narrower than PostgreSQL, not a semantic SQL engine.
        for call in re.finditer(r'([a-z_][a-z0-9_.]*) \(', text):
            name = call[1]
            before = text[:call.start()]
            structural = name in {'check','key','in','numeric','decimal','varchar','char','character','bit'}
            relation = bool(re.search(r'(?:create table if not exists|on|references) $',before))
            builtin_default = name in {'now','gen_random_uuid'} and before.endswith('default ') and text[call.end():].lstrip().startswith(')')
            if not structural and not relation and not builtin_default:
                reject('MIG000','Function/expression call outside the supported declarative subset')
        depth = 0
        for token in tokens:
            if token == '(': depth += 1
            elif token == ')': depth -= 1
            elif token == ',' and depth == 0 and text.startswith('alter '):
                reject('MIG000','Multiple ALTER actions in one statement are unsupported')
        if depth != 0: reject('MIG000','Unbalanced SQL parentheses')
        if re.search(r'\b(float|float4|float8|real)\b|\bdouble precision\b', text):
            reject('MIG001','Floating types are rejected conservatively, including all money-adjacent columns')
        if re.search(r'\b(?:as|add) enum\b', text): reject('MIG002','Native ENUM unsupported; architect-approved non-financial exceptions need separate reviewed support')
        if re.search(r'\brename\b',text) and text.startswith('alter '): reject('MIG007','In-place table/column renames break rolling compatibility')
        if re.match(r'(update|delete|truncate|insert|merge|copy|with)\b',text):
            names = [t for t in tokens if re.fullmatch(IDENT,t)]
            if any(protected(t) for t in names): reject('MIG003','Data mutation against additive-only financial/history tables')
            reject('MIG009','Deploy SQL data mutation/backfill unsupported; use separate bounded commands')
            continue
        table_match = re.match(r'create table if not exists ('+QNAME+r') \(',text)
        if table_match:
            table=table_match[1]
            if size(table) != 'new': reject('MIG000','CREATE TABLE must declare a new table; existing table changes need explicit ALTER')
            if not text.endswith(')'): reject('MIG000','Only literal parenthesized CREATE TABLE is supported')
            if re.search(r'\b(select|execute|do|function|procedure)\b',text): reject('MIG000','Dynamic/query-based CREATE TABLE is unsupported')
            if phase != 'EXPAND': reject('MIG000','New tables belong to EXPAND')
            continue
        index_match = re.match(r'create (?:unique )?index (concurrently )?if not exists ('+QNAME+r') on ('+QNAME+r') \(',text)
        if index_match:
            concurrent,index,table=index_match.groups(); table_size=size(table)
            info=metadata.get('indexes',{}).get(index,{})
            if info.get('table') != table or not marker(info.get('consumer_query')): reject('MIG000','Each index needs an exact table and named consumer query')
            if table_size in ('large','unknown') and not concurrent: reject('MIG004','Large-table indexes require CONCURRENTLY')
            if concurrent and (transactional is not False or not marker(info.get('invalid_index_recovery')) or retry.get('retry_safe') is not True):
                reject('MIG004','CONCURRENTLY requires nontransactional retry-safe execution and INVALID-index recovery protocol')
            if concurrent and len(statements) != 1:
                reject('MIG004', 'A concurrent index must be the only SQL statement in its migration companion')
            if phase != 'EXPAND': reject('MIG000','New indexes belong to EXPAND')
            continue
        alter = re.match(r'alter table ('+QNAME+r') (.+)',text)
        if alter:
            table,operation=alter.groups(); table_size=size(table)
            if operation.startswith('rename '): continue
            if operation.startswith('drop column ') or operation.startswith('drop constraint '):
                if protected(table): reject('MIG003',f'{table}: destructive changes to additive-only history are prohibited')
                contract()
                if not re.match(r'drop (column|constraint) if exists '+IDENT+r'(?: restrict)?$',operation):
                    reject('MIG000','Drops require IF EXISTS and cannot CASCADE; CHECK widening needs dedicated reviewed support')
                continue
            column = re.match(r'add (?:column )?if not exists ('+IDENT+r') (.+)',operation)
            if column:
                if phase != 'EXPAND': reject('MIG000','Column additions belong to EXPAND')
                if ' not null' in ' '+column[2]: reject('MIG006','Supported path: add nullable, bounded backfill, later verified CONTRACT SET NOT NULL')
                if protected(table) and ' default ' in ' '+column[2]: reject('MIG003','Protected-history additions must be nullable without history-rewriting defaults')
                if ' references ' in ' '+column[2]: reject('MIG008','Existing-table foreign keys require separate named NOT VALID/VALIDATE statements')
                definition = column[2]
                grammar = SCALAR_TYPE + r'(?: null)?' + ('' if protected(table) else r'(?: default '+CONSTANT+r')?')
                if not re.fullmatch(grammar,definition):
                    reject('MIG000','ADD COLUMN must match the complete closed scalar/nullable/constant-default grammar; implicit constraints, serial/identity/generated and other forms unsupported')
                    if protected(table):reject('MIG003','Protected history accepts only a plain nullable scalar column without inline constraints/defaults')
                    if re.search(r'\b(serial|bigserial|smallserial|identity|generated|primary key|not null)\b',definition):
                        reject('MIG006','Implicit or explicit NOT NULL/generation requires separately reviewed staged support')
                    if table_size in ('large','unknown') and re.search(r'\b(primary key|unique)\b',definition):
                        reject('MIG004','Implicit inline index build cannot bypass concurrent-index control')
                continue
            constraint = re.match(r'add constraint ('+IDENT+r') (.+)',operation)
            if constraint:
                name,body=constraint.groups(); added_constraints.add((table,name))
                if phase != 'EXPAND': reject('MIG005','Constraint additions/narrowing outside supported EXPAND require reviewed comparison support')
                if protected(table): reject('MIG003','Existing protected-table constraint replacement/change is outside additive-column/index support')
                if not (body.startswith('foreign key ') or body.startswith('check ')): reject('MIG000','Only named FOREIGN KEY/CHECK additions supported')
                if body.startswith('check ') and not re.fullmatch(r'check \( '+IDENT+r' is not null \)(?: not valid)?',body):
                    reject('MIG005','Existing CHECK additions require reviewed old/new semantics; this subset supports only the exact staged column IS NOT NULL form, never list/equality/OR substitutes')
                if table_size in ('large','unknown') and not body.endswith('not valid'): reject('MIG008','Large-table constraint additions require NOT VALID and later separate VALIDATE')
                if not marker(metadata.get('constraint_guards',{}).get(f'{table}.{name}')): reject('MIG000','Constraint creation requires explicit runner preflight/retry guard reference')
                continue
            validate=re.fullmatch(r'validate constraint ('+IDENT+r')',operation)
            if validate:
                key=(table,validate[1]);validated_constraints.add(key)
                if not marker(metadata.get('validation_evidence',{}).get(f'{table}.{validate[1]}')): reject('MIG008','Validation requires prior NOT VALID migration and measurement reference')
                if phase != 'EXPAND': reject('MIG000','Separate validation remains an EXPAND compatibility step')
                continue
            not_null=re.fullmatch(r'alter column ('+IDENT+r') set not null',operation)
            if not_null:
                column=not_null[1];contract();backfill(table,column)
                if protected(table): reject('MIG003','Protected history only supports nullable additive columns and indexes')
                if table_size in ('large','unknown'):
                    proof=metadata.get('not_null_validation',{}).get(f'{table}.{column}',{})
                    if not all(marker(proof.get(k)) for k in ('check_constraint','not_valid_migration','validated_migration','measurement_evidence')) or proof.get('not_valid_migration') == proof.get('validated_migration'):
                        reject('MIG008','Large-table NOT NULL needs separately staged and validated CHECK evidence')
                continue
            reject('MIG000','Unsupported ALTER form; type changes, CHECK widening, multiple actions and dynamic DDL need explicit reviewed support')
            continue
        drop=re.fullmatch(r'drop table if exists ('+QNAME+r')(?: restrict)?',text)
        if drop:
            size(drop[1]);contract()
            if protected(drop[1]): reject('MIG003','Protected financial/history tables cannot be dropped')
            continue
        reject('MIG000','Unsupported or non-idempotent SQL statement: '+text[:120])
    if added_constraints & validated_constraints: reject('MIG008','NOT VALID creation and VALIDATE must be separate migrations')
    return errors


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('migration_directory',type=Path)
    parser.add_argument('--json',type=Path)
    args=parser.parse_args(argv);results=[]
    try:
        root=args.migration_directory.resolve(strict=True)
        if not root.is_dir():raise ValueError('Migration root must be a directory')
    except (OSError,ValueError,RuntimeError) as exc:
        return emit_report([{'migration':None,'errors':[{'rule':'MIG000','detail':'Unavailable migration root: '+str(exc)}]}],args.json)
    phps=sorted(root.glob('*.php'))
    if not phps: results.append({'migration':None,'errors':[{'rule':'MIG000','detail':'No classified PHP migrations found'}]})
    for php in phps:
        meta=root/'metadata'/(php.stem+'.json');sql=root/'sql'/(php.stem+'.sql')
        try:
            if not all(p.resolve().is_relative_to(root) for p in (php,meta,sql)): raise ValueError('Companion path escapes migration root')
            raw=sql.read_bytes();metadata=json.loads(meta.read_text(encoding='utf-8'), object_pairs_hook=unique_json_object)
            if raw.startswith(b'\xef\xbb\xbf') or b'\r' in raw: raise ValueError('SQL companions require exact UTF-8 LF bytes without BOM')
            if not isinstance(metadata,dict): raise ValueError('Metadata must be an object')
            if metadata.get('migration_id')!=php.stem: raise ValueError('Metadata ID differs from PHP stem')
            errors=lint(raw.decode('utf-8'),metadata,php.read_text(encoding='utf-8'))
        except (OSError,ValueError,TypeError,KeyError) as exc: errors=[{'rule':'MIG000','detail':str(exc)}]
        results.append({'migration':php.name,'errors':errors})
    expected={p.stem for p in phps}
    for directory,suffix in (('sql','*.sql'),('metadata','*.json')):
        for companion in (root/directory).glob(suffix):
            if companion.stem not in expected: results.append({'migration':companion.name,'errors':[{'rule':'MIG000','detail':'Orphaned companion without classified PHP wrapper'}]})
    allowed = {p.relative_to(root).as_posix() for p in phps}
    allowed.update('sql/'+stem+'.sql' for stem in expected)
    allowed.update('metadata/'+stem+'.json' for stem in expected)
    for path in sorted(root.rglob('*')):
        if path.is_file() and path.name != '.gitkeep' and path.relative_to(root).as_posix() not in allowed:
            results.append({'migration':path.relative_to(root).as_posix(),'errors':[{'rule':'MIG000','detail':'Unclassified or nested migration member'}]})
    return emit_report(results,args.json)


def emit_report(results,output):
    report={'scope':'Static supported-subset SQL/metadata and PHP-wrapper checks only; runtime rollout/evidence claims are not proven','result':'FAIL' if any(r['errors'] for r in results) else 'PASS','migrations':results}
    if output:
        output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2));return int(report['result']=='FAIL')


def unique_json_object(pairs):
    result = {}
    for key,value in pairs:
        if key in result: raise ValueError('Duplicate metadata key: '+key)
        result[key]=value
    return result


if __name__=='__main__':sys.exit(main())
