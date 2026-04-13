🇵🇱 Polski | 🇬🇧 [English](README.md)

# SimpleDockerService

> **Prosty serwis REST w Pythonie do zapisywania/odczytywania wiadomości**

![Docker](https://img.shields.io/badge/ghcr.io-iatzek%2Fsimpledockerservice-blue)
![Python](https://img.shields.io/badge/python-3.13-blue)
![License](https://img.shields.io/badge/license-MIT-green)

---

## Adres usługi

http://localhost:10102/

---

## Przykład użycia

```bash
# Dodanie wiadomości
curl -X POST http://localhost:10102/list/ --data "Hello World"

# Odpowiedź
{"id": 1}

# Pobranie wiadomości
curl http://localhost:10102/list/1
```

---

## Endpointy

### GET /list/

Zwraca listę identyfikatorów wiadomości.

**Przykład:**

```bash
curl http://localhost:10102/list/
```

**Odpowiedź:**

```json
[1, 2, 3, 8]
```

---

### POST /list/

Dodaje nową wiadomość.

**Treść żądania:**
Surowe dane (tekst lub dane binarne)

**Przykład:**

```bash
curl -X POST http://localhost:10102/list/ -d "Wiadomość!"
```

**Odpowiedź:**

```json
{ "id": 10 }
```

---

### GET /list/{id}

Pobiera wiadomość o podanym ID.

**Przykład:**

```bash
curl http://localhost:10102/list/10
```

**Odpowiedź:**

```
Wiadomość!
```

**Błędy:**

* `404 Not Found`

---

### DELETE /list/{id}

Usuwa wiadomość.

**Odpowiedź:**

* `204 No Content`

---

## Uruchomienie w kontenerze

```bash
docker run --rm -p 10102:10102 -v localdata:/data ghcr.io/iatzek/simpledockerservice:latest
```

---

## Instalacja

### Linux / macOS

```bash
git clone https://github.com/iatzek/simpledockerservice
cd simpledockerservice
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python ./src/service.py
```

### Windows

```bash
git clone https://github.com/iatzek/simpledockerservice
cd simpledockerservice
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python src\service.py
```

---

## Budowanie obrazu

```bash
docker build . -t simpledockerservice:latest
```

---

## Uwagi

* `POST /list/` przyjmuje surowe dane (nie JSON)
* `GET /list/{id}` zwraca treść wiadomości
* Tłumaczenie wykonane z użyciem ChatGPT, 2026.04.13; zweryfikowane.