import marimo

__generated_with = "0.23.14"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    with open("./wordlist-german.txt") as f:
        wordlist = f.readlines()
    return mo, wordlist


@app.cell
def _(mo):
    city_input = mo.ui.text(label="Stadt", placeholder="LA")
    is_e_auto = mo.ui.checkbox(label="E-Auto")
    kennzeichen_view = mo.ui.checkbox(label="Kennzeichen Ansicht")
    mo.hstack([city_input, is_e_auto, kennzeichen_view], widths="equal")
    return city_input, is_e_auto, kennzeichen_view


@app.cell
def _(city_input, is_e_auto, kennzeichen_view, wordlist):
    if city_input.value:
        city = city_input.value.lower().strip()

        words = [w.lower().strip() for w in wordlist]
        words = filter(lambda w: len(w) == (len(city) + 2 + is_e_auto.value), words)
        words = filter(lambda w: w.startswith(city),words)

        if is_e_auto.value:
            words = filter(lambda w: w.strip().lower().endswith("e"), words)

        if kennzeichen_view.value:
            for w in [word[:len(city)] + " " + word[len(city):-1 if is_e_auto.value else None] + " " +  ("E" if is_e_auto.value else "") for word in words]:
                print(w.upper())

        else:
            for word in words:
                print(word)
    return


if __name__ == "__main__":
    app.run()
