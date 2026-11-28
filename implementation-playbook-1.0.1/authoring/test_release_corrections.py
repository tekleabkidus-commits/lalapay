import copy
import csv
import json
import unittest
from pathlib import Path
from live_registers import merge_rows,passing_evidence_errors
from section_mapping import GLOBAL_SOURCES, map_sections, mapping_diagnostics, scenario_counts
from build_library import sections_of, load_catalogs

ROOT=Path(__file__).resolve().parents[1]
SPEC=GLOBAL_SOURCES[2]

class ReleaseCorrections(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stages,cls.nodes=load_catalogs()
        cls.rules=json.loads((ROOT/'authoring/section-work-packages.json').read_text(encoding='utf-8'))['documents']
        with (ROOT/'registers/SOURCE-SECTIONS.csv').open(encoding='utf-8-sig') as stream:
            cls.sections=list(csv.DictReader(stream))

    def mapped(self,doc,prefix):
        rows=[r for r in self.sections if r['doc_id']==doc and r['title'].startswith(prefix)]
        self.assertEqual(len(rows),1,prefix)
        self.assertEqual(rows[0]['mapping_basis'],'section-level')
        return rows[0]['candidate_work_packages'].split(';')

    def test_spec_deposit_withdrawal_commission_and_security_have_actual_queues(self):
        self.assertIn('E10.03',self.mapped(SPEC,'12.2 '))
        self.assertNotIn('U3.05',self.mapped(SPEC,'12.2 '))
        self.assertIn('E7.04',self.mapped(SPEC,'16.9 '))
        self.assertIn('U3.05',self.mapped(SPEC,'24. '))
        self.assertIn('E3.05',self.mapped(SPEC,'24. '))
        self.assertNotIn('U3.05',self.mapped(SPEC,'37A.1 '))

    def test_misspelled_source_heading_and_unknown_task_are_rejected(self):
        with self.assertRaises(ValueError):
            map_sections('x',[(1,1,'Actual','# Actual')],['E0.01'],self.nodes,
                         {'x':[{'heading':'Invented','tasks':['E0.01'],'rationale':'Probe'}]})
        with self.assertRaises(ValueError):
            map_sections('x',[(1,1,'Actual','# Actual')],['E0.01'],self.nodes,
                         {'x':[{'heading':'Actual','tasks':['E999.01'],'rationale':'Probe'}]})

    def test_validator_flags_collapsed_large_single_substage_queue(self):
        rows=[{'doc_id':'spec','candidate_work_packages':'U3.05','mapping_basis':'document-level fallback'} for _ in range(21)]
        report=mapping_diagnostics([{'doc_id':'spec','classification':'SPEC'}],rows)
        self.assertEqual(report['suspicious_single_substage_documents'],['spec'])

    def test_live_execution_fields_and_custom_columns_survive_definition_change(self):
        old={'test_id':'E0.01-AC01','scenario':'Old definition','status':'FAIL','command':'python probe.py',
             'build_id':'dirty:abc','environment':'local','result_artifact':'failure.txt','reviewer':'Reviewer','custom_notes':'Keep this'}
        new={'test_id':'E0.01-AC01','scenario':'New definition','status':'NOT_RUN','command':'',
             'build_id':'','environment':'','result_artifact':'','reviewer':''}
        fields,rows,changes=merge_rows('ACCEPTANCE-SCENARIOS.csv',list(new),[new],list(old),[old])
        for field in ['status','command','build_id','environment','result_artifact','reviewer','custom_notes']:
            self.assertEqual(rows[0][field],old[field])
        self.assertEqual(rows[0]['scenario'],'New definition')
        self.assertEqual(len(changes),1)

    def test_removed_live_identifier_requires_explicit_migration(self):
        with self.assertRaises(ValueError):
            merge_rows('WORK-PACKAGES.csv',['task_id'],[],['task_id'],[{'task_id':'E0.01'}])

    def test_both_success_vocabularies_require_evidence(self):
        for status in ['PASS','PASSED']:
            self.assertTrue(passing_evidence_errors([{'test_id':'E0.01-AC01','status':status}]))
            self.assertFalse(passing_evidence_errors([{'test_id':'E0.01-AC01','status':status,
                'command':'python probe.py','build_id':'dirty:abc','environment':'local','result_artifact':'result.json'}]))

    def test_source_review_history_survives_reassignment(self):
        old={'unit_id':'SRC1-U001','candidate_work_packages':'U3.05','review_status':'REVIEWED_WITH_FINDINGS',
             'implemented_by':'code.php','verified_by':'prior.json','disposition_reason':'Partial review','requirement_classification':'NORMATIVE_REQUIREMENT'}
        new={'unit_id':'SRC1-U001','candidate_work_packages':'E7.04','review_status':'SOURCE_REVIEW_REQUIRED',
             'implemented_by':'','verified_by':'','disposition_reason':'','requirement_classification':'UNCLASSIFIED_SOURCE_UNIT'}
        _,rows,changes=merge_rows('SOURCE-UNITS.csv',list(new),[new],list(old),[old])
        self.assertEqual(rows[0]['verified_by'],'prior.json')
        self.assertEqual(rows[0]['review_status'],'REVIEWED_WITH_FINDINGS')
        self.assertEqual(rows[0]['requirement_classification'],'NORMATIVE_REQUIREMENT')
        self.assertTrue(changes)

    def test_repeated_acceptance_floors_keep_distinct_evidence_ids(self):
        self.assertEqual(scenario_counts(self.stages),{'acceptance_unique_texts':1042,'repeated_scenario_templates':2,'repeated_template_instances':204})
        ids=[f"{task['id']}-AC{i:02d}" for stage in self.stages for task in stage['substages'] for i,_ in enumerate(task['tests'],1)]
        self.assertEqual(len(ids),1244)
        self.assertEqual(len(set(ids)),1244)

if __name__=='__main__': unittest.main()
