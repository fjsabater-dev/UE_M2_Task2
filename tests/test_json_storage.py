import json
import pytest
from fastapi import HTTPException
from app.storage import json_storage

def test_save_and_load(tmp_path):
    data = {"customer": "Ñandú", "items": [1, 2, 3]}
    json_storage.save("test.json", data)
    assert json_storage.load("test.json", None) == data
    assert not (tmp_path / "test.tmp").exists() # The temporary file is replaced by the final one

def test_load_missing_file_returns_default():
    assert json_storage.load("missing.json", []) == []

def test_load_corrupted_file_raises_error(tmp_path):
    (tmp_path / "corrupted.json").write_text("{not valid json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError): # The test passes only if this error is raised
        json_storage.load("corrupted.json", [])

def test_save_error_raises_500(monkeypatch, tmp_path):
    blocker = tmp_path / "blocker"
    blocker.write_text("")
    monkeypatch.setattr(json_storage, "DATA_DIR", blocker) # A file where a folder is expected: writing fails
    with pytest.raises(HTTPException) as error:
        json_storage.save("test.json", [])
    assert error.value.status_code == 500
