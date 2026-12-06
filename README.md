# Monsoon Brawl 3D: Streamlit app

The 3D fighting game inside a Streamlit page. Game settings are in a sidebar, and the page has tabs for controls, moves, fighters and stages.

## Files

| File | What it is |
|---|---|
| `app.py` | The Streamlit app |
| `game.html` | The complete game in one file. It must sit next to `app.py` |
| `requirements.txt` | Tells Streamlit Cloud to install Streamlit |
| `.streamlit/config.toml` | Optional. Gives the page a dark theme that matches the game |

## Put it online for free (Streamlit Community Cloud)

1. Make a new GitHub repository, for example `monsoon-brawl-streamlit`.
2. Tap **Add file → Upload files**. Upload `app.py`, `game.html` and `requirements.txt`, with nothing inside a folder. Then tap **Commit changes**.
3. Optional dark theme: tap **Add file → Create new file**, type `.streamlit/config.toml` as the name, and paste in the contents of `config.toml`. Then tap **Commit changes**.
4. Go to **share.streamlit.io** and sign in with GitHub.
5. Tap **Create app** (or **New app**). Pick your repository, branch **main**, and main file **app.py**. Then tap **Deploy**.
6. After a minute or two you get a link like `https://your-app-name.streamlit.app`.

## Run it on your computer

```
pip install streamlit
streamlit run app.py
```

## Playing

- Click the game once so it receives your keyboard. On a phone, turn it sideways and tap to start.
- Open the sidebar (the arrow at the top left) to change difficulty, graphics, music, sound, announcer and game height. Changing a setting restarts the game.
- **Graphics → Fast** gives the smoothest play on phones and older laptops. **Auto** picks Fast on touch screens.
- The sidebar also has a button to download the game as one HTML file for offline play.

All fighters, stages, music and code are original.
