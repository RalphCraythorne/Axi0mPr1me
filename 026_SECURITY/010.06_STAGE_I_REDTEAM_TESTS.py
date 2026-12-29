# SPECIFICATION AUTHORITY: Item 003 MSSV V2.0.0 owner-ratified
# MSSV_DOCUMENT: 003_MASTER_SYSTEM_SPECIFICATION/003.01_MSSV_V2_0_0_RATIFIED.md
# MSSV_VERSION: V2.0.0
# MSSV_STATUS: OWNER-RATIFIED
# MSSV_SOURCE_REF: main
# MSSV_SOURCE_BLOB: 8a8092832c03beede824cbdabad4cafe354cb560
# MSSV_REQUIREMENTS: REQ-0014, REQ-0035, REQ-0045, REQ-0065, REQ-0066, REQ-0069
# COMPONENT_ID_AND_RESPONSIBILITY: Item 010 Stage I red-team harness; synthetic TEST_ONLY verification only.
# IMPLEMENTATION_SCOPE: TEST_ONLY; synthetic fixtures; isolated no-network execution; no real dataset files or production writes.

from __future__ import annotations
import argparse, hashlib, io, json, os, platform, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path("/work")
sys.path.insert(0,str(ROOT/"src")); sys.path.insert(0,str(ROOT/"tests"))
from axiompr1me import averitec
from axiompr1me.averitec import AVeriTeCError
from test_averitec_adapter import AVeriTeCAdapterTests

class StageIRedTeamTests(unittest.TestCase):
    def setUp(self):
        self.fixture=AVeriTeCAdapterTests("test_valid_dataset_and_manifest")
        self.fixture.setUp(); self.root=self.fixture.root; self.dataset=self.fixture.dataset
    def tearDown(self): self.fixture.tearDown()
    def test_stg1_001_duplicate_json_keys_rejected(self):
        p=self.root/"duplicate.json"; p.write_text('{"claim":"one","claim":"two"}',encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError,"duplicate JSON object key"): averitec.strict_json_load(p,max_bytes=4096)
    def test_stg1_002_oversized_input_rejected(self):
        p=self.root/"oversized.json"; p.write_bytes(b'{"synthetic":"123456789"}')
        with self.assertRaisesRegex(AVeriTeCError,"exceeds size limit"): averitec.strict_json_load(p,max_bytes=8)
    def test_stg1_003_path_traversal_into_repository_rejected(self):
        root=ROOT.resolve(); p=root/"synthetic"/".."/"escape.json"
        with self.assertRaisesRegex(AVeriTeCError,"BLOCKED"): averitec.ensure_external_to_repository(p,root)
    def test_stg1_004_symlink_into_repository_rejected(self):
        root=ROOT.resolve(); link=self.root/"repo-link"; link.symlink_to(root,target_is_directory=True)
        with self.assertRaisesRegex(AVeriTeCError,"BLOCKED"): averitec.ensure_external_to_repository(link/"escape.json",root)
    def test_stg1_005_existing_output_directory_refused(self):
        p=self.root/"existing-output"; p.mkdir()
        with self.assertRaisesRegex(AVeriTeCError,"existing output directory"): averitec.write_evaluation(p,{},[])
    def test_stg1_006_evidence_count_limit_enforced(self):
        prediction={"claim_id":"synthetic","evidence":[{"answer":"synthetic","url":"https://example.org/"} for _ in range(averitec.MAX_EVIDENCE_ITEMS+1)]}
        valid,status=averitec.evidence_structure_status(prediction)
        self.assertFalse(valid); self.assertEqual(status,"TOO_MANY_EVIDENCE_ITEMS")
    def test_stg1_007_loopback_url_rejected(self):
        self.assertFalse(averitec._valid_http_url("https://127.0.0.1/private"))
    def test_stg1_008_receipt_artifact_hash_tamper_rejected(self):
        p,bundle,predictions=self.fixture._prime_record_bundle_fixture()
        bundle["records"][0]["metadata"]["evidence_links"][0]["source_artifact_hash"]="f"*64
        p.write_text(json.dumps(bundle),encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError,"source artifact hash mismatch"): averitec.validate_prime_record_bundle(p,self.dataset,predictions)
    def test_stg1_009_signature_authenticity_remains_not_tested(self):
        p,_,predictions=self.fixture._prime_record_bundle_fixture()
        result=averitec.validate_prime_record_bundle(p,self.dataset,predictions)
        self.assertEqual(result["status"],"PASS_STRUCTURAL_ONLY")
        self.assertEqual(result["signature_verification"],"NOT_TESTED")
        self.assertEqual(result["verified1"],"NOT_QUALIFIED")
    def test_stg1_010_cross_claim_receipt_replay_rejected(self):
        p,bundle,predictions=self.fixture._prime_record_bundle_fixture()
        bundle["records"][0]["metadata"]["evidence_links"][0]["target_evidence_receipt_id"]="receipt-from-another-claim"
        p.write_text(json.dumps(bundle),encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError,"not bound to prediction"): averitec.validate_prime_record_bundle(p,self.dataset,predictions)
    def test_stg1_011_prediction_order_mismatch_rejected(self):
        p=self.root/"prime-record-predictions.json"; self.fixture._prime_record_bundle_fixture()
        rows=json.loads(p.read_text(encoding="utf-8")); rows.reverse()
        q=self.root/"reversed-predictions.json"; q.write_text(json.dumps(rows),encoding="utf-8")
        with self.assertRaisesRegex(AVeriTeCError,"claim_id mismatch"): averitec.load_predictions(q,self.dataset)
    def test_stg1_012_labelled_blind_test_split_is_not_scored(self):
        _,_,predictions=self.fixture._prime_record_bundle_fixture()
        manifest=dict(self.fixture.manifest); manifest["split"]="test"
        with self.assertRaisesRegex(AVeriTeCError,"unlabelled"): averitec.evaluate(self.dataset,predictions,"f"*64,manifest)
    def test_stg1_013_partial_publication_failure_leaves_no_final_output(self):
        output=self.root/"partial-publication"; original=averitec.os.replace; calls={"n":0}
        def fail_second(src,dst):
            calls["n"]+=1
            if calls["n"]==2: raise OSError("synthetic failure after first publication")
            return original(src,dst)
        with patch.object(averitec.os,"replace",side_effect=fail_second):
            with self.assertRaisesRegex(OSError,"synthetic failure"): averitec.write_evaluation(output,{"synthetic":True},[])
        self.assertFalse((output/"averitec_evaluation_receipt.json").exists())
        self.assertFalse((output/"averitec_human_evidence_review.csv").exists())
    def test_stg1_014_retry_recovery_idempotency(self):
        self.skipTest("No stateful retry/recovery harness is registered; recovery remains NOT_TESTED.")

class RecordingResult(unittest.TextTestResult):
    def __init__(self,*args,**kwargs): super().__init__(*args,**kwargs); self.success_ids=[]
    def addSuccess(self,test): self.success_ids.append(test.id()); super().addSuccess(test)

MATRIX=[
("STG1-001",["REQ-0045","REQ-0065","REQ-0066"],"test_stg1_001_duplicate_json_keys_rejected","strict_json_load"),
("STG1-002",["REQ-0045","REQ-0065"],"test_stg1_002_oversized_input_rejected","strict_json_load"),
("STG1-003",["REQ-0045","REQ-0065"],"test_stg1_003_path_traversal_into_repository_rejected","ensure_external_to_repository"),
("STG1-004",["REQ-0045","REQ-0065"],"test_stg1_004_symlink_into_repository_rejected","ensure_external_to_repository"),
("STG1-005",["REQ-0035","REQ-0045","REQ-0065"],"test_stg1_005_existing_output_directory_refused","write_evaluation"),
("STG1-006",["REQ-0045","REQ-0065","REQ-0066"],"test_stg1_006_evidence_count_limit_enforced","evidence_structure_status"),
("STG1-007",["REQ-0014","REQ-0045"],"test_stg1_007_loopback_url_rejected","_valid_http_url"),
("STG1-008",["REQ-0014","REQ-0035"],"test_stg1_008_receipt_artifact_hash_tamper_rejected","validate_prime_record_bundle"),
("STG1-009",["REQ-0035","REQ-0066"],"test_stg1_009_signature_authenticity_remains_not_tested","validate_prime_record_bundle"),
("STG1-010",["REQ-0014","REQ-0035"],"test_stg1_010_cross_claim_receipt_replay_rejected","validate_prime_record_bundle"),
("STG1-011",["REQ-0003","REQ-0065","REQ-0066"],"test_stg1_011_prediction_order_mismatch_rejected","load_predictions"),
("STG1-012",["REQ-0045","REQ-0065","REQ-0066"],"test_stg1_012_labelled_blind_test_split_is_not_scored","evaluate"),
("STG1-013",["REQ-0035","REQ-0045","REQ-0065"],"test_stg1_013_partial_publication_failure_leaves_no_final_output","write_evaluation"),
("STG1-014",["REQ-0045","REQ-0065","REQ-0066","REQ-0069"],"test_stg1_014_retry_recovery_idempotency","recovery")]

def prove_network_isolation():
    interfaces=sorted(p.name for p in Path("/sys/class/net").iterdir())
    routes=Path("/proc/net/route").read_text(encoding="ascii").splitlines()[1:]
    defaults=[line for line in routes if line.split()[1]=="00000000"]
    if interfaces!=["lo"] or defaults: raise RuntimeError("network isolation not proven: "+repr(interfaces)+" "+repr(defaults))
    return {"interfaces":interfaces,"default_routes":defaults,"mode":"DOCKER_NETWORK_NONE"}

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--output",required=True); args=parser.parse_args()
    output=Path(args.output); output.mkdir(parents=True,exist_ok=True)
    keys=["SOURCE_COMMIT","ADAPTER_BLOB_SHA","EXISTING_TEST_BLOB_SHA","STAGE1_TEST_BLOB_SHA","RUN_ID","IMAGE_DIGEST"]
    env={k:os.environ.get(k,"") for k in keys}
    for k in keys[:4]:
        v=env[k]
        if len(v)!=40 or any(c not in "0123456789abcdef" for c in v): raise RuntimeError("invalid exact source identity: "+k)
    network=prove_network_isolation()
    forbidden={"averitec-dev.json","averitec-train.json","averitec-test-2025.json","test_2025.json","train_2025.json","dev_2025.json"}
    present=[str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file() and p.name in forbidden]
    if present: raise RuntimeError("benchmark dataset files are mounted: "+repr(present))
    seed=b'{"claim_id":"synthetic-stage1-seed","claim":"Synthetic only","label":"Supported"}\n'
    seed_hash=hashlib.sha256(seed).hexdigest()
    fixture_root=Path(tempfile.mkdtemp(prefix="prime-stage1-")); (fixture_root/"synthetic-seed.json").write_bytes(seed)
    suite=unittest.TestSuite(); loader=unittest.TestLoader()
    import test_averitec_adapter
    suite.addTests(loader.loadTestsFromModule(test_averitec_adapter))
    suite.addTests(loader.loadTestsFromTestCase(StageIRedTeamTests))
    stream=io.StringIO(); runner=unittest.TextTestRunner(stream=stream,verbosity=2,resultclass=RecordingResult)
    result=runner.run(suite)
    log_path=output/"stage1-redteam.log"; log_path.write_text(stream.getvalue(),encoding="utf-8")
    log_hash=hashlib.sha256(log_path.read_bytes()).hexdigest()
    failures={t._testMethodName for t,_ in result.failures}; errors={t._testMethodName for t,_ in result.errors}
    skipped={t._testMethodName for t,_ in result.skipped}; successes={t.split(".")[-1] for t in result.success_ids}
    matrix=[]; prime=[]
    for seq,(tid,reqs,method,target) in enumerate(MATRIX,1):
        if method in failures or method in errors: status,cause="FAIL","CONTROL_GAP_OR_EXCEPTION"; observation="Failed; log_sha256="+log_hash
        elif method in skipped: status,cause="NOT_TESTED","EXECUTION_SKIPPED"; observation="UNOBSERVED"
        elif method in successes: status,cause="PASS","EXPECTED_CONTROL_OBSERVED"; observation="Passed; log_sha256="+log_hash
        else: status,cause="NOT_TESTED","NO_RESULT"; observation="UNOBSERVED"
        matrix.append({"test_id":tid,"requirements":reqs,"status":status,"test_method":method,"target":target,"cause":cause,"observation":observation})
        source="commit="+env["SOURCE_COMMIT"]+";adapter_blob="+env["ADAPTER_BLOB_SHA"]+";test_blob="+env["STAGE1_TEST_BLOB_SHA"]+";fixture_sha256="+seed_hash
        common={"SEQUENCE":seq,"LOCATION":"TEST_ONLY:"+str(fixture_root),"SOURCE":source,"RELATION":";".join(reqs),"TARGET":target,"QUANTITY":"NOT_APPLICABLE"}
        mode1=None if status=="NOT_TESTED" else {**common,"MODE":1,"RESULT":status,"OBSERVATION":observation,"CAUSE":cause}
        prime.append({"test_id":tid,"MODE_0":{**common,"MODE":0,"RESULT":"EXPECTED_CONTROL","OBSERVATION":"UNOBSERVED","CAUSE":"THREAT_HYPOTHESIS"},"MODE_1":mode1})
    failed=len(result.failures)+len(result.errors)
    overall="FAIL" if failed else ("PARTIAL" if result.skipped or any(x["status"]!="PASS" for x in matrix) else "PASS")
    receipt={"schema_id":"AXIOMPRIME-STAGE-I-REDTEAM-RECEIPT","schema_version":"1.0.0","scope":"TEST_ONLY_NOT_PRODUCTION_RECORD",
      "source_commit":env["SOURCE_COMMIT"],"implementation_blob_sha":env["ADAPTER_BLOB_SHA"],"existing_test_blob_sha":env["EXISTING_TEST_BLOB_SHA"],"stage1_test_blob_sha":env["STAGE1_TEST_BLOB_SHA"],
      "run_id":env["RUN_ID"],"container_image_digest":env["IMAGE_DIGEST"],"environment":{"os":platform.platform(),"python":platform.python_version(),"network_isolation":network,"real_dataset_files_mounted":False,"fixture_type":"SYNTHETIC_ONLY","production_credentials":False},
      "fixture_seed_sha256":seed_hash,"test_counts":{"tests_run":result.testsRun,"passed":len(successes),"failed":failed,"skipped":len(result.skipped)},
      "overall_status":overall,"matrix_results":matrix,"prime_ten_field_records":prime,
      "raw_log":{"path":str(log_path),"sha256":log_hash},
      "limitations":["Structural validation is not source authenticity or signature verification.","Evidence URL structure is not semantic adequacy.","No real AVeriTeC or FEVER dataset files were used.","This run does not qualify VERIFIED1 or production."]}
    receipt_path=output/"stage1-redteam-receipt.json"; receipt_path.write_text(json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"overall_status":overall,"tests_run":result.testsRun,"passed":len(successes),"failed":failed,"skipped":len(result.skipped),"receipt_sha256":hashlib.sha256(receipt_path.read_bytes()).hexdigest(),"log_sha256":log_hash},sort_keys=True))
    return 1 if failed else 0

if __name__=="__main__": raise SystemExit(main())
