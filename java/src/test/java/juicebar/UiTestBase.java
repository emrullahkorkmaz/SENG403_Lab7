package juicebar;

import com.microsoft.playwright.Browser;
import com.microsoft.playwright.BrowserContext;
import com.microsoft.playwright.Page;
import com.microsoft.playwright.Playwright;
import com.microsoft.playwright.Tracing;
import com.microsoft.playwright.options.AriaRole;
import com.microsoft.playwright.options.Cookie;
import java.nio.file.Paths;
import java.util.List;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.TestInfo;

/**
 * Starts the browser for the UI tests. You do not need to change this file.
 * Every test gets the field "page": a new, empty browser tab in a headless Chromium
 * (a browser without a window). After every test, the last screen and a trace are
 * saved in the folder java/test-results/.
 */
abstract class UiTestBase {
    static Playwright playwright;
    static Browser browser;
    BrowserContext context;
    Page page;

    @BeforeAll
    static void startBrowser() {
        playwright = Playwright.create();
        browser = playwright.chromium().launch();
    }

    @AfterAll
    static void stopBrowser() {
        playwright.close();
    }

    /** Every test is a visitor who has already closed the welcome dialog and the
     *  cookie message of Juice Shop (the shop remembers this in two cookies). */
    @BeforeEach
    void newVisitor() {
        String url = JuiceShop.url();
        // With baseURL, page.navigate("/#/login") opens JUICE_URL + "/#/login".
        context = browser.newContext(new Browser.NewContextOptions().setBaseURL(url));
        context.addCookies(List.of(
                new Cookie("welcomebanner_status", "dismiss").setUrl(url),
                new Cookie("cookieconsent_status", "dismiss").setUrl(url),
                new Cookie("language", "en").setUrl(url)));
        context.setDefaultTimeout(10_000);   // a missing element fails the test after 10 seconds
        context.tracing().start(new Tracing.StartOptions().setScreenshots(true).setSnapshots(true));
        page = context.newPage();
    }

    @AfterEach
    void saveLastScreenAndTrace(TestInfo test) {
        String name = test.getTestMethod().orElseThrow().getName();
        page.screenshot(new Page.ScreenshotOptions().setPath(Paths.get("test-results", name + ".png")));
        context.tracing().stop(new Tracing.StopOptions().setPath(Paths.get("test-results", name + "-trace.zip")));
        context.close();
    }

    /** Opens the shop and searches like a customer: search icon, text, Enter. */
    void searchFor(String text) {
        page.navigate("/");
        page.getByRole(AriaRole.BUTTON, new Page.GetByRoleOptions().setName("Open search")).click();
        page.getByRole(AriaRole.TEXTBOX).fill(text);
        page.keyboard().press("Enter");
    }
}
