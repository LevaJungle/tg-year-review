import json
import argparse
from tkinter import Tk
from tkinter import filedialog
from tqdm import tqdm

root = Tk()
root.withdraw()

TotalSymbols = 0
TotalWords = 0
TotalReplies = 0
TotalReactions = 0

j = 0

parser = argparse.ArgumentParser()
parser.add_argument("-l", "--language", type=str, default="eng", choices=["eng","ru"], help="Language")
args = parser.parse_args()

if args.language == "ru":
    translate = {
        "lang": "ru",
        "filetitle":"Выберите JSON файл экспорта истории чата Telegram",
        "file":"Исходные файлы JSON",
        "allfiles": "Все файлы",
        "analysis":"Анализ",
        "year":"Итоги года в ",
        "messages":"Отправлено сообщений: ",
        "words":"Отправлено слов: ",
        "symbols":"Отправлено символов: ",
        "replies":"Отправлено ответов: ",
        "reactions":"Поставлено реакций: ",
        "symbolsM":"Среднее количество символов на сообщение: ",
        "reactionsM":"Среднее количество реакций на сообщение: ",
        "repliesM":"Среднее ответов на сообщение: "
    }
else:
    translate = {
        "lang":"eng",
        "filetitle":"Select the Telegram JSON history export file",
        "file": "JSON files",
        "allfiles": "Allfiles",
        "analysis":"Analysis",
        "year":" year review",
        "messages":"Messages sent: ",
        "words":"Words sent: ",
        "symbols":"Symbols sent: ",
        "replies":"Replies sent: ",
        "reactions":"Reactions: ",
        "symbolsM":"Average symbols per message: ",
        "reactionsM":"Average reactions per message: ",
        "repliesM":"Average replies per message: "
    }


bansymbols = str.maketrans({"!": " ", "@": " ", "#": " ", "№": " ", "$": " ", ";": " ", ":": " ", "'": " ", "/": " ", "*": " ", "-": " ", "+": " ", ".": " ", ",": " ", "<": " ", ">": " ", "`": " ", "~": " ", "(": " ", ")": " ", "{": " ", "}": " ", "[": " ", "]": " ", "|": " ", "&": " ", "%": " ", "^": " ", "_": " "})

file_path = filedialog.askopenfilename(
    title=translate["filetitle"],
    filetypes=((translate["file"], "*.json"), (translate["allfiles"], "*.*"))
)

if file_path:
    with open(file_path, 'r', encoding='utf-8') as f:
        chatdata = json.load(f)
else:
    print("file was not selected")
    raise SystemExit

if type(chatdata) != dict:
    print("probably wrong file")
    raise SystemExit

groupname = chatdata["name"]

chatdata = chatdata["messages"]
messageslen = len(chatdata)
if messageslen == 0:
    print("no messages")
    raise SystemExit

for message in tqdm(chatdata, desc=translate["analysis"], unit=" msg"):
    reactions = 0
    if "text" in message:
        if(message["type"] == "message"):
            if(type(message["text"]) == str):
                TotalWords += len(message["text"].translate(bansymbols).split())
                TotalSymbols += len(message["text"])

    if "reactions" in message:
        for j in message["reactions"]:
            TotalReactions += j["count"]

    if "reply_to_message_id" in message:
        TotalReplies += 1

if translate["lang"] == "eng":
    exportText = "\n" + groupname + translate["year"]
else:
    exportText = "\n" + translate["year"] + groupname

exportText = exportText + "\n\n" + translate["messages"] + str(messageslen)
exportText = exportText + "\n" + translate["words"] + str(TotalWords)
exportText = exportText + "\n" + translate["symbols"] + str(TotalSymbols)
exportText = exportText + "\n" + translate["replies"] + str(TotalReplies)
exportText = exportText + "\n" + translate["reactions"] + str(TotalReactions)

exportText = exportText + "\n\n" + translate["symbolsM"] + str(round(TotalSymbols / messageslen, 2))
exportText = exportText + "\n" + translate["reactionsM"] + str(round(TotalReactions / messageslen, 2))
exportText = exportText + "\n" + translate["repliesM"] + str(round(TotalReplies / (messageslen - TotalReplies), 2))

print(exportText)