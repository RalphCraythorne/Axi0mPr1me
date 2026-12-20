from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
import json, sqlite3
import pytest
from axiompr1me.core import (
    Draft, Ledger, pump_draft, FIELDS, DRAFT_FIELDS, validate, decode_no_duplicates,
    require_test_only, ProductionBlocked, ValidationError
)

def test_staging_has_no_sequence_and_commit_assigns_it(tmp_path):
    l=Ledger(tmp_path/"ledger.db","L1"); d=pump_draft()
    assert l.prepare(d)["sequence"] is None
    assert l.count()==0
    c=l.commit(d)
    assert c["sequence"]==1 and tuple(c["record"])==FIELDS

def test_duplicate_json_key_rejected():
    with pytest.raises(ValidationError): decode_no_duplicates('{"MODE":0,"MODE":1}')

def test_mode_bool_rejected():
    d=pump_draft(); d.values["MODE"]=True
    with pytest.raises(ValidationError): validate(d)

def test_binary_float_rejected():
    d=pump_draft(); d.values["QUANTITY"]=42.0
    with pytest.raises(ValidationError): validate(d)

def test_unobserved_differs_from_zero(tmp_path):
    l=Ledger(tmp_path/"l.db","L"); a=l.commit(pump_draft())
    d=pump_draft(); d.values["OBSERVATION"]=0; b=l.commit(d)
    assert a["record"]["OBSERVATION"]=="UNOBSERVED"
    assert b["record"]["OBSERVATION"]==0

def test_metadata_time_bound_into_identity(tmp_path):
    l=Ledger(tmp_path/"l.db","L"); a=l.commit(pump_draft())
    d=pump_draft(); d.metadata["measurement_time"]="2026-12-19T10:01:00"; b=l.commit(d)
    assert a["record_content_hash"]==b["record_content_hash"]
    assert a["metadata_hash"]!=b["metadata_hash"]
    assert a["record_identity_hash"]!=b["record_identity_hash"]

def test_cause_requires_existing_record(tmp_path):
    l=Ledger(tmp_path/"l.db","L"); d=pump_draft(); d.values["CAUSE"]=99
    with pytest.raises(ValidationError): l.commit(d)

def test_readback_verifies(tmp_path):
    l=Ledger(tmp_path/"l.db","L"); r=l.commit(pump_draft())
    assert l.read(r["sequence"])["verification"]=="PASS"

def test_append_only_triggers(tmp_path):
    p=tmp_path/"l.db"; l=Ledger(p,"L"); l.commit(pump_draft())
    c=sqlite3.connect(p)
    with pytest.raises(sqlite3.IntegrityError): c.execute("UPDATE records SET mode=1 WHERE sequence=1")
    c.rollback()
    with pytest.raises(sqlite3.IntegrityError): c.execute("DELETE FROM records WHERE sequence=1")
    c.close()

def test_sequence_increases_across_modes(tmp_path):
    l=Ledger(tmp_path/"l.db","L"); a=l.commit(pump_draft())
    d=pump_draft(); d.values["MODE"]=1; d.values["OBSERVATION"]=42
    b=l.commit(d); assert (a["sequence"],b["sequence"])==(1,2)

def test_concurrent_commits_unique_sequence(tmp_path):
    l=Ledger(tmp_path/"l.db","L")
    def put(i):
        d=pump_draft(); d.values["RESULT"]=f"claim-{i}"; return l.commit(d)["sequence"]
    with ThreadPoolExecutor(max_workers=8) as ex: seq=list(ex.map(put,range(16)))
    assert sorted(seq)==list(range(1,17))

def test_production_profile_rejected():
    with pytest.raises(ProductionBlocked): require_test_only("PRODUCTION")

def test_test_key_boundary_negative_test():
    # A test fixture identity is never eligible for production. This assertion
    # is intentionally independent of signature cryptography, not a signature claim.
    with pytest.raises(ProductionBlocked): require_test_only("PRODUCTION")
