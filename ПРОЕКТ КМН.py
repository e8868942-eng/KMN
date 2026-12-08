import FreeSimpleGUI as sg
import random

sg.theme("DarkBlue3")

items = ["ROSE.png", "FLOW.png", "4.png"]

layout = [
    [sg.Text("🎰 ОТКРОЙ КЕЙС CS:GO!", font=("Arial", 20), text_color="gold",
             justification="center", expand_x=True)],
    [sg.Image("img/KMN.png", key="-CASE-", size=(200, 200))],
    [sg.Text("", key="-RESULT-", font=("Arial", 16), text_color="white",
             justification="center", expand_x=True)],
    [sg.Image("", key="-ITEM1-", size=(200, 200)),
     sg.Image("", key="-ITEM2-", size=(200, 200)),
     sg.Image("", key="-ITEM3-", size=(200, 200))],
    [sg.Button("🔓 Открыть кейс", font=("Arial", 14), size=(15, 1)),
     sg.Button("🚪 Выход", font=("Arial", 14), size=(15, 1))]
]

window = sg.Window("Кейс CS:GO", layout, element_justification="center",
                   finalize=True, background_color="#1a1a2e")

while True:
    event, values = window.read()

    if event == sg.WIN_CLOSED or event == "🚪 Выход":
        break

    if event == "🔓 Открыть кейс":
        window["-RESULT-"].update("")

        # ВАЖНО: возвращаем видимость всем трём картинкам перед анимацией
        window["-ITEM1-"].update(visible=True)
        window["-ITEM2-"].update(visible=True)
        window["-ITEM3-"].update(visible=True)

        # Анимация: три картинки быстро меняются
        for _ in range(15):
            fake = [random.choice(items) for _ in range(3)]
            window["-ITEM1-"].update(f"img/{fake[0]}")
            window["-ITEM2-"].update(f"img/{fake[1]}")
            window["-ITEM3-"].update(f"img/{fake[2]}")
            window.read(timeout=80)

        # Выбираем одну случайную
        winner = random.choice(items)

        # Показываем только её, остальные скрываем
        window["-ITEM1-"].update(f"img/{winner}")
        window["-ITEM2-"].update(visible=False)
        window["-ITEM3-"].update(visible=False)

        window["-RESULT-"].update(f"🎉 Выпало: {winner}")

window.close()
