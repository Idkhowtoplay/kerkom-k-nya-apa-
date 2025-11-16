import json
import os
import argparse
import datetime

f = "nigga.json"

def open_json():
    if not os.path.exists(f):
        return []
    with open(f, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []
        
def save_json(s):
    with open(f, "w") as file:
        return json.dump(s, file, indent=4)

def main():
    parser = argparse.ArgumentParser(description='''                    
                    .::.
                  .:'  .:
        ,MMM8&&&.:'   .:'
       MMMMM88&&&&  .:'
      MMMMM88&&&&&&:'
      MMMMM88&&&&&&
    .:MMMMM88&&&&&&
  .:'  MMMMM88&&&&
.:'   .:'MMM8&&&'
:'  .:'
'::'  jgs''')
    subparsers = parser.add_subparsers(dest="command")

    c = subparsers.add_parser("create", help="Membuat")
    c.add_argument("title", help="Title notepad")
    c.add_argument("content", help="Notepad content")
    c.add_argument("tag", help="tag is tag")

    s = subparsers.add_parser("show", help="Show all Notepad")

    u = subparsers.add_parser("update", help="Update Notepad")
    u.add_argument("i", type=int, help="Id Notepad")
    u.add_argument("title", help="Update title")
    u.add_argument("content", help="Update content")
    u.add_argument("tag", help="tag is tag")

    d = subparsers.add_parser("delete", help="Delete Note by Id")
    d.add_argument("i", type=int, help="Id Note")

    e = subparsers.add_parser("search", help="search note")
    e.add_argument("s", type=str, help="lalal")

    args = parser.parse_args()

    if args.command == "create":
        create(args.title, args.content, args.tag)
    elif args.command == "update":
        update(args.i, args.title, args.content, args.tag)
    elif args.command == "delete":
        delete(args.i)
    elif args.command == "show":
        show()
    elif args.command == "search":
        search(args.s)

def date():
    date = datetime.datetime.now()
    return date.strftime("%Y-%m-%d")

def id():
    note = open_json()
    id = 1 + len(note)
    return id

def create(t, c, g):
    notes = open_json()
    note = {
        "Id": id(),
        "Title": t,
        "Content": c,
        "Tag": g,
        "Created_at": date(),
        "Updated_at": date() 
    }
    notes.append(note)
    save_json(notes)
    print("Note success created sybau")

def update(id, title, content, tag):
    note = open_json()
    for i in note:
        if i["Id"] == id:
            i["Title"] = title
            i["Content"] = content
            i["Tag"] = tag
            i["Updated_at"] = date()
    save_json(note)
    print(f"Update {id} was successfull")

def delete(id):
    note = open_json()
    note.pop(id - 1)
    save_json(note)
    print(f"Deleted {id} was successfull")

def show():
    note = open_json()
    print(f"{"Id":<3}{"Title":<12}{"Content":<12}{"Tag":12}{"Created":<12}{"Updated":<12}")
    for i in note:
        print(f"{i["Id"]:<3}{i["Title"]:<12}{i["Content"]:<12}{i["Tag"]:<12}{i["Created_at"]:<12}{i["Updated_at"]}")

def search(a):
    note = open_json()
    print(f"{"Id":<3}{"Title":<12}{"Content":<12}{"Tag":12}{"Created":<12}{"Updated":<12}")
    for i in note:
        if a in i["Title"]:
            print(f"{i["Id"]:<3}{i["Title"]:<12}{i["Content"]:<12}{i["Tag"]:<12}{i["Created_at"]:<12}{i["Updated_at"]}")
        elif a in i["Content"]:
            print(f"{i["Id"]:<3}{i["Title"]:<12}{i["Content"]:<12}{i["Tag"]:<12}{i["Created_at"]:<12}{i["Updated_at"]}")
        elif a in i["Tag"]:
            print(f"{i["Id"]:<3}{i["Title"]:<12}{i["Content"]:<12}{i["Tag"]:<12}{i["Created_at"]:<12}{i["Updated_at"]}")

main()
        


