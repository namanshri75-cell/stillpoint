# Stillpoint

A small focus timer for the work in front of you. No account, app install, or
third-party request: run it locally, choose a focus or rest interval, and keep
your completed sessions in this browser.

The interface is deliberately quiet rather than dashboard-like: warm paper,
ink, and a single moss accent make the clock the centre of attention. The
timer continues while the tab is in the background and records sessions in
`localStorage`; clearing this browser's site data clears the history.

## Run

Requires Python 3.10 or newer. From this directory:

```sh
python3 app.py
```

Open [http://127.0.0.1:8765](http://127.0.0.1:8765). Stop the server with
Ctrl+C. Use `--port 9000` to choose another local port.

## Check

```sh
python3 -m unittest -v
```

Stillpoint is a personal timer, not a medical or productivity service. It
does not send timer or session data anywhere.

The page follows a product-first design approach inspired by
[unslop](https://github.com/heydamir/unslop); the visual design and code here
are original.
