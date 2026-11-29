# SENG 403 · Lab 7 — API tests and UI tests on Juice Shop

In this lab you test the same shop at two levels. In Part A your tests talk to Juice Shop over HTTP, without a browser (API tests). In Part B your tests open Juice Shop in a real browser and do what a customer does (UI tests with Playwright).

## The story

You work for the company that runs the Juice Shop online shop. Until now a person has tested the shop by hand before every release. This takes a long time, and last month a release went out with a broken search.

Your manager says: "Please automate the most important checks. Write API tests for the search, the login and the basket. Then write UI tests for what the customer sees in the browser." The worksheet tells you each step.

## Open the worksheet

- Worksheet: https://gokcer.github.io/SENG403_Lab7/SENG403_Lab7_Worksheet.html
- Cheatsheet: https://gokcer.github.io/SENG403_Lab7/SENG403_Lab7_Cheatsheet.html

Open the worksheet in your own browser and write your answers there. Your browser saves your answers. Use the same browser on the same computer until you finish. At the end, click **Download my answers**.

**The expected result of every test comes from a rule in the worksheet, never from what the program returns.**

## Start the lab in GitHub Codespaces (recommended)

You do not need to install anything on your computer.

1. Sign in to GitHub.
2. Click the **Fork** button at the top of this page. Then click **Create fork**. Now you have your own copy of the lab.
3. In **your fork**, click the green **Code** button. Open the **Codespaces** tab and click **Create codespace on main**.
4. Wait a few minutes. The first start downloads two containers: one for your code (Python, Java, Maven, a Chromium browser for Playwright, VS Code extensions) and one with **Juice Shop**. When the terminal says `Lab 7 is ready`, you can start.
5. Open the worksheet and the cheatsheet from the links at the top of this page.

**Juice Shop in your browser:** open the **Ports** tab (next to the Terminal). Port **3000 (Juice Shop)** has a globe icon: click it. This Juice Shop is only yours. Your tests can change its data; nobody else sees it.

**Save your work often.** Commit and push it to your fork: open the **Source Control** view on the left, write a short message, click **Commit**, then **Sync Changes**.

A codespace uses your free monthly Codespaces hours. When you finish, stop it: click **Codespaces** in the bottom-left corner and choose **Stop Current Codespace**.

## Choose one track

You work in Python **or** in Java. Choose one track at the top of the worksheet.

### Python track

In the main folder of the lab:

```bash
pytest -v
```

The output ends with `4 passed, 1 skipped`. This is the setup step. Run only one file, or only one test:

```bash
pytest -v test_api.py
```

```bash
pytest -v test_ui.py -k log_in
```

You can also run the tests from the **Testing** view (the flask icon on the left).

### Java track

```bash
cd java
```

```bash
mvn -q test
```

No output means all tests passed. The results are in `target/surefire-reports`. Run only one class, or only one test:

```bash
mvn -q test -Dtest=UiTest
```

```bash
mvn -q test -Dtest='UiTest#customerCanLogIn'
```

## See what the browser saw

The codespace has no screen. Playwright runs the browser **headless**: a real Chromium, but without a window. You can still see what happened:

| What | Python track | Java track |
|---|---|---|
| Screenshots that a test takes itself | folder `screenshots/` | folder `java/screenshots/` |
| The last screen of a test | folder `test-results/` (only for a test that **failed**) | folder `java/test-results/` (for every test) |
| A trace: every step with a picture of the page | `trace.zip` in `test-results/` (only for a test that failed; for every test: `pytest test_ui.py --tracing on`) | `<test name>-trace.zip` in `java/test-results/` |

Click a `.png` file in the VS Code Explorer to open it. To look at a trace: right-click the `.zip` file, choose **Download**, then open https://trace.playwright.dev in your browser and drop the file on the page. The trace stays in your browser; it is not uploaded.

### Juice Shop somewhere else

The tests use the address in the environment variable `JUICE_URL` (default `http://localhost:3000`). If your teacher says so, you can use another Juice Shop, for example:

```bash
JUICE_URL=https://juice.armikom.com pytest -v
```

## Work on your own computer (optional)

Clone your fork. Start Juice Shop with Docker: `docker run --rm -p 3000:3000 bkimminich/juice-shop:v20.3.0`. Python track: Python 3.10 or newer, then `pip install -r requirements.txt` and `playwright install chromium`. Java track: JDK 17 or newer and Maven (the first run downloads JUnit, REST Assured, Playwright and its browsers; this takes a few minutes).

## The files

| File | What it is |
|---|---|
| `test_api.py` | Part A: API tests against Juice Shop. You add your tests here |
| `test_ui.py` | Part B: UI tests with Playwright. You change and add tests here |
| `conftest.py` | Helpers (fixtures): `juice_url`, `new_customer`, and the setup of the browser `page` |
| `pytest.ini`, `requirements.txt` | Settings for pytest and the list of Python tools |
| `java/` | The same in Java: `src/test/java/juicebar/ApiTest.java` (Part A), `UiTest.java` (Part B), `JuiceShop.java` and `UiTestBase.java` (helpers) |
| `SENG403_Lab7_Worksheet.html` | The worksheet |
| `SENG403_Lab7_Cheatsheet.html` / `.pdf` | Words, commands and examples |
| `.devcontainer/` | The Codespaces setup (two containers: lab + Juice Shop) |

## Hand in

1. the file that you get with the **Download my answers** button,
2. your test files (`test_api.py` and `test_ui.py`, or `ApiTest.java` and `UiTest.java`).

**Ethics:** run your tests only against your own Juice Shop or the class Juice Shop, never against a real website.
