"""Label the messages in an mbox export and print a table."""
import json, mailbox, sys, urllib.request
from config import API_KEY, BASE_URL, LABELS, MODEL


def ask(system, text):
    req = urllib.request.Request(BASE_URL + "/chat/completions", method="POST",
        headers={"Authorization": "Bearer " + API_KEY, "Content-Type": "application/json"},
        data=json.dumps({"model": MODEL, "messages": [
            {"role": "system", "content": system}, {"role": "user", "content": text}]}).encode())
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def main(path):
    system = "Pick the one label that fits the email best. Answer with the label only: " + ", ".join(LABELS)
    for msg in mailbox.mbox(path):
        head = "From: %s\nSubject: %s" % (msg["from"], msg["subject"])
        print("%-12s %s" % (ask(system, head).strip(), msg["subject"]))


if __name__ == "__main__":
    main(sys.argv[1])
