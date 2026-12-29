# Chibai · Mizo–English phrasebook

Look up short everyday phrases in either language, even without a Mizo keyboard.
Typing **tunge** finds **Tûnge i hming?** and typing **tha** matches **ṭha**.
The original spelling stays visible. This starter collection has nine draft
phrase pairs for language practice. It cannot translate arbitrary sentences.
Native-speaker review is welcome.

## Run locally

With Python 3.12 installed, open a terminal in the extracted project folder.
On Windows run `py app.py`. On Linux or macOS run `python3 app.py`.
Open [the phrasebook](http://127.0.0.1:8000/) in a browser.
Press Ctrl+C in the terminal to stop. No packages, keys or internet connection
are required. The local development server logs requests to the terminal.

## JSON API

Open [a sample lookup](http://127.0.0.1:8000/api/search?q=hello) while the server runs.

```json
[{"mizo":"Chibai","english":"Hello"}]
```

GET /api/search accepts an optional UTF-8 query parameter named q.
Omit q to list all entries. A missing match returns an empty array.
Search uses case-insensitive substring matching and ignores diacritics.
Distinct words can therefore appear together in results.

## Contribute

Edit phrases.json and add a two-string array with Mizo first and English second.
Use your own examples, preserve tone marks and explain any regional wording in
the pull request. Include a test for changes to matching behavior.
Restart the server after editing. Run `py -m unittest -v` on Windows or
`python3 -m unittest -v` elsewhere. The same tests run on pushes and pull requests.

## License

MIT. See LICENSE.
