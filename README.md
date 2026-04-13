# SimpleDockerService
> **Simple Python REST service implementing storying and retrieving messages**

![Docker](https://img.shields.io/badge/ghcr.io-iatzek%2Fsimpledockerservice-blue)
![Python](https://img.shields.io/badge/python-3.13-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Base URL

http://localhost:10102/

## Quick Example

```bash
# Add a new message
curl -X POST http://localhost:10102/list/ --data "Hello World"

# Response
{"id": 1}

# Get message
curl http://localhost:10102/list/1

## Endpoints

### GET /list/

List all message IDs.

**Example:**
```bash
curl http://localhost:10102/list/

**Response:**
```json
[1, 2, 3, 8]

### POST /list/

Create a new message.

**Request body:**
Raw text (plain text or binary data)

**Example:**
```bash
curl -X POST http://localhost:10102/list/ -d "Message!"

**Response:**
```json
{ "id": 10 }

### GET /list/{id}

Retrieve a message.

**Example:**
curl http://localhost:10102/list/10

**Response:**
```json
Message!

**Errors**
- `404 NOT FOUND`

### DELETE /list/{id}

Delete a message.

**Response:**
- `204 No Content`

## Run from Container
```bash
docker run --rm -p 1234:10101 -v localdata:/data ghcr.io/iatzek/simpledockerservice:latest

## Installation

### Windows
```bash
git clone https://github.com/iatzek/simpledockerservice
cd simpledockerservice
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python src\service.py

### Linux
```bash
git clone https://github.com/iatzek/simpledockerservice
cd simpledockerservice
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python ./src/service.py

### Building container
```bash
docker build . -t simpledockerservice:latest

## Run from Container
```bash
docker run --rm -p 1234:10101 -v localdata:/data ghcr.io/iatzek/simpledockerservice:latest

