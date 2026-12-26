from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import closing
import sqlite3

inputs = Path(__file__).resolve().parent / "inputs"
fixture = (inputs / "Fido2DatabaseCredentialMigrationTest.kt").read_text(encoding="utf-8")
start = fixture.index("CREATE TABLE user_consent_record")
end = fixture.index('"""', start)
schema = fixture[start:end]
start = fixture.index("INSERT INTO user_consent_record")
end = fixture.index('"""', start)
seed = fixture[start:end]
select_consent = """SELECT device_id,ip_address,user_agent,credential_id,rp_id
FROM user_consent_record WHERE id = 'synthetic-consent'"""
paired = (inputs / "PairedDevice.sq").read_text(encoding="utf-8")
paired_schema = paired.split("insert_or_replace:", 1)[0]
def query(name):
    return paired.split(name + ":", 1)[1].split(";", 1)[0].strip()
with TemporaryDirectory(prefix="sec065-sql-") as folder:
    db = Path(folder) / "synthetic.db"
    with closing(sqlite3.connect(db)) as connection, connection:
        connection.executescript(schema)
        connection.executescript(seed)
        assert connection.execute(select_consent).fetchone() == (
            "synthetic-device", "synthetic-ip", "synthetic-agent",
            "synthetic-credential", bytes([1, 2, 3]),
        )
        connection.executescript((inputs / "3.sqm").read_text(encoding="utf-8"))
        connection.executescript(paired_schema)
        for address, alias in [("02:00:00:00:00:01", "synthetic-target"),
                               ("02:00:00:00:00:02", "synthetic-control")]:
            connection.execute(query("insert_or_replace"), (address, 1, 2, alias, None, None))
    target, control = "02:00:00:00:00:01", "02:00:00:00:00:02"
    with closing(sqlite3.connect(db)) as connection, connection:
        assert connection.execute(select_consent).fetchone() == (
            None, None, None, "synthetic-credential", bytes([1, 2, 3]),
        )
        assert connection.execute(query("select_by_address"), (target,)).fetchone()[3] == "synthetic-target"
        assert connection.execute(query("select_by_address"), (control,)).fetchone()[3] == "synthetic-control"
        assert connection.execute(query("delete_by_address"), (target,)).rowcount == 1
    with closing(sqlite3.connect(db)) as connection:
        assert connection.execute(query("select_by_address"), (target,)).fetchone() is None
        assert connection.execute(query("select_by_address"), (control,)).fetchone()[3] == "synthetic-control"
print("SQLite", sqlite3.sqlite_version)
print("PASS consent context null and credential/RP retained after reopen")
print("PASS paired address lookup after reopen, target deletion survives another reopen, control retained")
