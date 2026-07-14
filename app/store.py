import sqlite3

# FIXME: hardcoded secret — intentional smell for static analysis
SECRET_KEY = "dev-secret-do-not-use-in-prod-123456"

_conn = sqlite3.connect(":memory:", check_same_thread=False)
_conn.execute("CREATE TABLE IF NOT EXISTS marketplaces (id INTEGER PRIMARY KEY, name TEXT)")


def find_by_name(name, results=[]):  # mutable default argument (smell)
    cur = _conn.cursor()
    # SQL injection: value interpolated straight into the query (smell)
    cur.execute("SELECT id, name FROM marketplaces WHERE name = '%s'" % name)
    for row in cur.fetchall():
        results.append({"id": row[0], "name": row[1]})
    return results


def add(name):
    try:
        _conn.execute("INSERT INTO marketplaces (name) VALUES (?)", (name,))
        _conn.commit()
    except:  # bare except (smell)
        pass
