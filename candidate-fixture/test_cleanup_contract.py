"""Pure declarations/order checks. No component owner, resource I/O, process or crypto."""
from dataclasses import replace
import hashlib
import json
import unittest

from cleanup_contract import (ARTIFACTS, COMMON_EDGES, CONTRACT_SHA256, FAMILIES, OWNER_SHA256, SCOPE,
    ArtifactEvidence, AuditIntent, CleanupContractFailure, CleanupPlan, ResourceEvidence,
    ResourceFamilyDeclaration, UnavailableCleanupExecutor, prepare_cleanup_contract)
from precheck import FixtureExecutionDisabled


def plan(mode='FAILURE', plane='ci'):
    initial = {'ORDERLY': ['enter-admin-only-teardown', 'audited-admin-disable-logins-and-terminate-sessions'],
               'FAILURE': [], 'RECOVERY': ['load-previous-exact-run-records']}[mode]
    actions = initial + ['revoke-all-access', 'verify-registered-ownership', 'terminate-clients-and-sessions',
        'terminate-native-families', 'remove-private-leases', 'remove-encrypted-object-map', 'destroy-accessible-root',
        'terminate-broker-and-pid-namespace', 'verify-network-tmpfs-fd-trust-absence', 'verify-host-residue', 'retain-pending-recovery-status']
    artifacts = tuple(ArtifactEvidence(role, OWNER_SHA256 if role == 'source-owner' else CONTRACT_SHA256 if role == 'fixture-contract' else None,
                                       None, None) for role in ARTIFACTS)
    return CleanupPlan(plane, 'a' * 32, CONTRACT_SHA256, OWNER_SHA256, mode, mode != 'RECOVERY', False,
        tuple(ResourceFamilyDeclaration(name, ()) for name in FAMILIES), artifacts, (), tuple(actions),
        (AuditIntent('retain-pending-recovery-status', 'RECOVERY_EVIDENCE_PATH_UNIMPLEMENTED'),))


class CleanupContractTests(unittest.TestCase):
    def test_all_three_routes_both_planes_remain_pending_and_unavailable(self):
        for plane in ('local', 'ci'):
            for mode in ('ORDERLY', 'FAILURE', 'RECOVERY'):
                result = prepare_cleanup_contract(plan(mode, plane)); data = json.loads(result.metadata)
                self.assertEqual(SCOPE, result.scope); self.assertEqual(hashlib.sha256(result.metadata).hexdigest(), result.metadata_sha256)
                self.assertEqual('CLEANUP_PENDING', data['cleanup_state']); self.assertEqual('NOT_ADOPTED', data['source_status'])
                self.assertEqual('UNAVAILABLE_NOT_CREATED', data['runtime_state'])
                self.assertEqual(sorted(FAMILIES), data['missing_registered_family_ids'])
                self.assertEqual(8, len(data['mandatory_open_gates']))
                with self.assertRaises(FixtureExecutionDisabled): UnavailableCleanupExecutor().execute(result)

    def test_each_required_family_and_artifact_entry_must_be_explicit_even_when_missing(self):
        p = plan()
        for field in ('families', 'artifacts'):
            rows = getattr(p, field)
            for i in range(len(rows)):
                with self.subTest(field=field, i=i), self.assertRaises(CleanupContractFailure):
                    prepare_cleanup_contract(replace(p, **{field: rows[:i] + rows[i+1:]}))
            with self.assertRaises(CleanupContractFailure): prepare_cleanup_contract(replace(p, **{field: (rows[0],) * len(rows)}))

    def test_nine_or_fourteen_ids_never_prove_complete_resource_coverage(self):
        for count in (9, 14):
            p = plan(); families = (replace(p.families[0], registered_ids=tuple(f'{i:032x}' for i in range(1, count+1))),) + p.families[1:]
            data = json.loads(prepare_cleanup_contract(replace(p, families=families)).metadata)
            self.assertEqual(count, len(data['resource_ids_without_supplied_absence']))
            self.assertEqual(12, len(data['missing_registered_family_ids']))
            self.assertEqual('NOT_ESTABLISHED_BY_FAMILY_OR_ID_COUNTS', data['complete_resource_coverage'])
            self.assertEqual('CLEANUP_PENDING', data['cleanup_state'])

    def test_all_matching_artifacts_and_absence_references_still_require_actual_verification(self):
        p = plan()
        families = tuple(replace(row, registered_ids=(f'{i:032x}',)) for i, row in enumerate(p.families, 1))
        artifacts = tuple(replace(row, declared_sha256=row.declared_sha256 or 'b'*64,
            supplied_observed_sha256=row.declared_sha256 or 'b'*64, evidence_record_id=f'{i:032x}') for i, row in enumerate(p.artifacts, 50))
        evidence = tuple(ResourceEvidence(row.family, row.registered_ids[0], f'{i:032x}', f'{i+50:032x}', 'ABSENCE_REPORTED_UNVERIFIED')
                         for i, row in enumerate(families, 100))
        data = json.loads(prepare_cleanup_contract(replace(p, families=families, artifacts=artifacts, resource_evidence=evidence)).metadata)
        self.assertEqual([], data['missing_registered_family_ids']); self.assertEqual([], data['resource_ids_without_supplied_absence'])
        self.assertTrue(all(x['status'] == 'MATCHING_SUPPLIED_OBSERVATION_NOT_VERIFIED' for x in data['artifact_evidence']))
        self.assertEqual('SUPPLIED_REFERENCES_NOT_OPENED_OR_VERIFIED', data['evidence_state'])
        self.assertEqual('CLEANUP_PENDING', data['cleanup_state']); self.assertEqual(8, len(data['mandatory_open_gates']))

    def test_declared_artifact_identity_conflict_and_missing_observation_are_distinct(self):
        p = plan(); role = 'broker-code'
        rows = tuple(replace(x, declared_sha256='b'*64, supplied_observed_sha256='c'*64, evidence_record_id='1'*32) if x.role == role else x for x in p.artifacts)
        data = json.loads(prepare_cleanup_contract(replace(p, artifacts=rows)).metadata)
        statuses = {x['artifact']: x['status'] for x in data['artifact_evidence']}
        self.assertEqual('SUPPLIED_IDENTITY_CONFLICT', statuses[role]); self.assertEqual('DECLARED_PIN_ONLY', statuses['source-owner'])
        self.assertEqual('DECLARATION_MISSING', statuses['independent-watchdog'])

    def test_orphan_duplicate_wrong_family_and_unproven_absence_observations_reject(self):
        p = plan(); f = replace(p.families[0], registered_ids=('1'*32,)); p = replace(p, families=(f,) + p.families[1:])
        good = ResourceEvidence(f.family, '1'*32, '2'*32, '3'*32, 'ABSENCE_REPORTED_UNVERIFIED')
        for evidence in [(replace(good, registered_id='4'*32),), (replace(good, family=p.families[1].family),),
                (good, good), (replace(good, identity_evidence_id=None),), (replace(good, absence_evidence_id=None),),
                (replace(good, supplied_outcome='VERIFIED_DESTROYED'),), (replace(good, supplied_outcome='UNKNOWN'),)]:
            with self.assertRaises(CleanupContractFailure): prepare_cleanup_contract(replace(p, resource_evidence=evidence))

    def test_unknown_and_identity_mismatch_evidence_remain_missing_absence(self):
        p = plan(); f = replace(p.families[0], registered_ids=('1'*32,)); p = replace(p, families=(f,) + p.families[1:])
        for outcome, identity in [('UNKNOWN', None), ('IDENTITY_MISMATCH', '2'*32)]:
            evidence = ResourceEvidence(f.family, '1'*32, identity, None, outcome)
            data = json.loads(prepare_cleanup_contract(replace(p, resource_evidence=(evidence,))).metadata)
            self.assertEqual(['1'*32], data['resource_ids_without_supplied_absence']); self.assertEqual('CLEANUP_PENDING', data['cleanup_state'])

    def test_each_required_order_edge_rejects_reversal(self):
        for mode in ('ORDERLY', 'FAILURE', 'RECOVERY'):
            p = plan(mode)
            edges = list(COMMON_EDGES)
            if mode == 'ORDERLY': edges += [('enter-admin-only-teardown', 'audited-admin-disable-logins-and-terminate-sessions'),
                ('audited-admin-disable-logins-and-terminate-sessions', 'revoke-all-access')]
            else: edges += [('revoke-all-access', 'verify-registered-ownership')]
            if mode == 'RECOVERY': edges += [('load-previous-exact-run-records', 'revoke-all-access')]
            for first, second in edges:
                actions = list(p.actions); i, j = actions.index(first), actions.index(second); actions[i], actions[j] = actions[j], actions[i]
                with self.subTest(mode=mode, first=first, second=second), self.assertRaises(CleanupContractFailure):
                    prepare_cleanup_contract(replace(p, actions=tuple(actions)))

    def test_independent_client_and_native_stop_order_is_not_forced_into_one_total_order(self):
        p = plan(); actions = list(p.actions); i, j = actions.index('terminate-clients-and-sessions'), actions.index('terminate-native-families')
        actions[i], actions[j] = actions[j], actions[i]
        result = prepare_cleanup_contract(replace(p, actions=tuple(actions)))
        self.assertEqual(actions, json.loads(result.metadata)['plan']['actions'])

    def test_no_orderly_admin_after_audit_failure_or_unavailable_broker(self):
        p = plan('ORDERLY')
        for changes in [dict(broker_available_metadata=False), dict(original_audit_failed_metadata=True)]:
            with self.assertRaises(CleanupContractFailure): prepare_cleanup_contract(replace(p, **changes))
        for mode in ('FAILURE', 'RECOVERY'):
            p = plan(mode)
            with self.assertRaises(CleanupContractFailure):
                prepare_cleanup_contract(replace(p, actions=('audited-admin-disable-logins-and-terminate-sessions',) + p.actions[1:]))

    def test_original_writer_cannot_write_after_broker_exit_or_failed_audit(self):
        p = plan()
        prepare_cleanup_contract(replace(p, audit_intents=(AuditIntent('destroy-accessible-root', 'ORIGINAL_BROKER_JOURNAL'),)))
        for after in ('terminate-broker-and-pid-namespace', 'verify-host-residue', 'retain-pending-recovery-status'):
            with self.assertRaises(CleanupContractFailure): prepare_cleanup_contract(replace(p, audit_intents=(AuditIntent(after, 'ORIGINAL_BROKER_JOURNAL'),)))
        for changes in [dict(broker_available_metadata=False), dict(original_audit_failed_metadata=True)]:
            with self.assertRaises(CleanupContractFailure):
                prepare_cleanup_contract(replace(p, **changes, audit_intents=(AuditIntent('revoke-all-access', 'ORIGINAL_BROKER_JOURNAL'),)))
        with self.assertRaises(CleanupContractFailure):
            prepare_cleanup_contract(replace(p, audit_intents=(AuditIntent('retain-pending-recovery-status', 'NEW_APPROVED_JOURNAL'),)))

    def test_record_reuse_restart_resume_or_destroyed_actions_are_not_accepted(self):
        p = plan()
        for action in ('resume-old-root', 'reattach-old-mount', 'restart-native', 'mark-destroyed', 'admit-new-run', p.actions[1]):
            with self.assertRaises(CleanupContractFailure): prepare_cleanup_contract(replace(p, actions=(action,) + p.actions[1:]))

    def test_exact_types_source_pins_resource_bounds_and_fixed_errors(self):
        p = plan()
        class EqualStr(str):
            def __eq__(self, other): raise AssertionError('custom equality must not execute')
        cases = [dict(plane=EqualStr('ci')), dict(mode=EqualStr('FAILURE')), dict(run_id='A'*32), dict(contract_sha256='0'*64),
                 dict(broker_available_metadata=1), dict(families=list(p.families)), dict(actions=(EqualStr(p.actions[0]),) + p.actions[1:]),
                 dict(families=(replace(p.families[0], registered_ids=('1'*32,)*2),) + p.families[1:]),
                 dict(families=(replace(p.families[0], registered_ids=tuple(f'{i:032x}' for i in range(65))),) + p.families[1:]),
                 dict(artifacts=(replace(p.artifacts[0], declared_sha256='0'*64),) + p.artifacts[1:])]
        for changes in cases:
            with self.assertRaisesRegex(CleanupContractFailure, '^CLEANUP_PLAN_METADATA_INVALID$'):
                prepare_cleanup_contract(replace(p, **changes))

    def test_plan_is_lossless_and_inventory_sorting_does_not_reorder_actions(self):
        p = plan(); result = prepare_cleanup_contract(p)
        reordered = replace(p, families=tuple(reversed(p.families)), artifacts=tuple(reversed(p.artifacts)))
        self.assertEqual(result, prepare_cleanup_contract(reordered))
        self.assertEqual(list(p.actions), json.loads(result.metadata)['plan']['actions'])
        self.assertEqual(p, plan())


if __name__ == '__main__':
    unittest.main(verbosity=2)
