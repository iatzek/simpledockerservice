#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Apr 12 15:03:20 2026

"""

from flask import Flask
from flask import make_response, jsonify, g, Response, request, abort
import sqlite3
from datetime import datetime, UTC

import os
import json
import logging


_logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


app = Flask(__name__)

# DB location from the environment; default to list.db
db = os.environ.get('DB', 'list.db')


def get_db():
    # g is a request context, so we make a connection once 
    if "db" not in g:
        g.db = sqlite3.connect(db)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    _logger.info("Making sure db exists")
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS list (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TIMESTAMP NOT NULL,
            msg TEXT NOT NULL
        )
    """)
    db.execute("CREATE INDEX IF NOT EXISTS idx_date ON list(date)")
    db.commit()

def append_new_msg(msg : str |bytes) -> int:
    _logger.info("Appending new message %s", msg)
    db = get_db()
    date = datetime.now(UTC)

    iQ = "INSERT INTO list(date, msg) VALUES (?, ?)"
    cursor = db.execute(iQ, (date, msg))
    db.commit()
    
    # id [primary key] of last INSERT
    id = cursor.lastrowid

    _logger.debug("Assigned ID=%d", id)
    return id

def fetch_msg(id : int) -> str | None:
    _logger.info("Fetching message %d", id)
    db = get_db()
    
    sQ = "SELECT msg FROM list WHERE id = ?"

    row = db.execute(sQ, (id,)).fetchone()
    
    if row:
        _logger.debug("Message %d is %s", id, row)
        row = row[0]

    return row

def delete_msg(id : int):
    _logger.info("Deleting message %d", id)    
    db = get_db()
    
    dQ = "DELETE FROM list WHERE id=?"
    
    db.execute(dQ, (id, ))
    db.commit()

def fetch_ids() -> list[int]:
    _logger.info("Fetching all ids")
    db = get_db()
    
    sQ = "SELECT id FROM list"
    rows = db.execute(sQ).fetchall()
    if rows:
        _logger.info("Number of returned ids: %d", len(rows))
        rows = [x[0] for x in rows]
    else:
        rows = []

    return rows

@app.route('/list/', methods=["GET"])
def get_list():
    ids = fetch_ids()
   
    return make_response(jsonify(ids), 200)

@app.route('/list/', methods=["POST"])
def append_list():

    # body can contain text or binary data
    data = request.get_data()
    if not data:
        _logger.info("Empty message was not added")
        abort(400, description="Empty body") 

    #with that exception, we take the message exactly as is
    ret = append_new_msg(data)
    if ret:
        return make_response(jsonify({"id" : ret}), 201)
    else:
        abort(500)

@app.route('/list/<int:id>', methods=["GET"])
def get_msg(id):
    # we return message as it was submitted
    msg = fetch_msg(id)

    if not msg:
        abort(404)
    
    #return make_response(msg.decode('utf-8'), 200)
    return make_response(msg, 200)
        
    
@app.route('/list/<int:id>', methods=["DELETE"])
def remove_msg(id : int):
    delete_msg(id)

    return make_response('OK', 204)


@app.route('/', methods=["GET"])
def info():
    html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Example Service</title>
</head>
<body>
    <h1>Example Service</h1>

    <p>Endpoints:</p>
    <ul>
        <li><code>/list</code> [GET] – List IDs of all messages</li>
        <li><code>/list</code> [POST] – Add a new message (raw body), returns JSON with the message ID</li>
        <li><code>/list/{id}</code> [GET] – Get message with given ID</li>
        <li><code>/list/{id}</code> [DELETE] – Delete message with given ID</li>
    </ul>
</body>
</html>
    """
    return html


if __name__ == '__main__':
    with app.app_context():
        init_db()
    app.run(host = '0.0.0.0', port = 10101, debug = True)