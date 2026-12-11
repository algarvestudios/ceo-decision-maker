# CEO Decision Maker

Before you make a major decision, ask a horse.

- **Run it:** [Download `index.html`](https://raw.githubusercontent.com/algarvestudios/ceo-decision-maker/main/index.html) and open it in a browser. Type a question or pick an example, then click **Consult the horse**. It runs offline without an AI model, server, dependencies, or API key.
- **Read or edit the code:** [`source.html`](source.html) contains the HTML, CSS, and JavaScript without the embedded image bytes. GitHub can display this file even though the standalone `index.html` is too large for its code viewer.

After editing `source.html`, run `python3 build.py` to rebuild `index.html` using the horse images already embedded in it. Keep the image slots in order. Run `python3 build.py --check` to verify that `index.html` matches the source.

[Download the 24-second demo video](ceo-decision-maker-three-questions.mp4). The demo is scripted: the horse approves all three decisions. The webpage gives random answers.

Built by [Algarve Studios](https://algarvestudios.dev/). The horse footage was adapted from [Horse in a stable gazing outside](https://mixkit.co/free-stock-video/horse-in-a-stable-gazing-outside-100647/) under the [Mixkit Stock Video Free License](https://mixkit.co/license/). That license applies to the footage in the page and demo.
