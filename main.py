from tkinter import *
import requests
from deep_translator.exceptions import (
    RequestError,
    TooManyRequests,
    TranslationNotFound,
)


from deep_translator import GoogleTranslator, MyMemoryTranslator

cache = {}

def get_quote():
    try:
        r = requests.get("https://api.kanye.rest")
        r.raise_for_status()
        quote = r.json()["quote"]
    except requests.RequestException:
        canvas.itemconfig(quote_text, text="Impossible de récupérer une citation.")
        return

    canvas.itemconfig(quote_text, text=traduire(quote))


def traduire(texte):
    if texte in cache:
        return cache[texte]

    services = [
        GoogleTranslator(source="en", target="fr"),
        MyMemoryTranslator(source="en-US", target="fr-FR"),
    ]
    for service in services:
        try:
            cache[texte] = service.translate(texte)
            return cache[texte]
        except (RequestError, TooManyRequests, TranslationNotFound,
                requests.RequestException, StopIteration) as e:
            print(f"{type(service).__name__} : {type(e).__name__}")

    return texte






window = Tk()
window.title("Kanye Says...")
window.config(padx=50, pady=50)

canvas = Canvas(width=400, height=500, highlightthickness=0)
background_img = PhotoImage(file="background.png")
canvas.create_image(200, 250, image=background_img)
quote_text = canvas.create_text(
    200, 240,
    text="Kanye West mindset",
    width=300,
    font=("Arial", 18, "bold"),
    fill="white",
    justify="center"
)
canvas.grid(row=0, column=0)

kanye_img = PhotoImage(file="kanye.png")
kanye_button = Button(image=kanye_img, highlightthickness=0, command=get_quote)
kanye_button.grid(row=1, column=0)



window.mainloop()