package juicebar;

import static com.microsoft.playwright.assertions.PlaywrightAssertions.assertThat;

import com.microsoft.playwright.Page;
import com.microsoft.playwright.options.AriaRole;
import com.microsoft.playwright.options.LoadState;
import java.nio.file.Paths;
import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.Test;

/**
 * Part B. UI tests: Playwright opens Juice Shop in a real browser (headless Chromium)
 * and does what a customer does: it clicks, types and reads the page.
 * The field "page" and the method searchFor(text) come from UiTestBase.
 */
class UiTest extends UiTestBase {

    // ---------------- Step B1: run this test and look at what it saved ----------------

    @Test
    void customerCanLogIn() {
        JuiceShop.Customer c = JuiceShop.newCustomer();
        page.navigate("/#/login");
        page.getByLabel("Text field for the login email").fill(c.email());
        page.getByLabel("Text field for the login password").fill(c.password());
        page.getByRole(AriaRole.BUTTON, new Page.GetByRoleOptions().setName("Login").setExact(true)).click();

        assertThat(page.getByText("All Products")).isVisible();
        assertThat(page.getByText("Apple Pomace")).isVisible();
        page.getByRole(AriaRole.BUTTON, new Page.GetByRoleOptions().setName("Show/hide account menu")).click();
        assertThat(page.getByRole(AriaRole.MENUITEM, new Page.GetByRoleOptions().setName("Logout"))).isVisible();
        assertThat(page.getByRole(AriaRole.MENUITEM, new Page.GetByRoleOptions().setName("Go to user profile")))
                .containsText(c.email());
        page.screenshot(new Page.ScreenshotOptions().setPath(Paths.get("screenshots", "b1-logged-in.png")));
    }

    // ---------------- Step B2: this test passes. What does it check? ----------------

    @Test
    void searchForLemon() {
        searchFor("lemon");
        page.waitForLoadState(LoadState.NETWORKIDLE);   // only for the screenshot: wait until the page is quiet
        page.screenshot(new Page.ScreenshotOptions().setPath(Paths.get("screenshots", "b2-search-lemon.png")));
    }

    // Step B2: write searchWithoutResults() here.

    // ---------------- Step B3: two customers look at the same product ----------------

    /** Clicks the product Banana Juice and checks the name and the price in the dialog (rule D). */
    void checkBananaJuiceDetails() {
        page.locator("div.products-grid > app-product:nth-child(3) div.info-box").click();
        assertThat(page.locator("#mat-mdc-dialog-0 h1")).hasText("Banana Juice (1000ml)");
        assertThat(page.locator(
                "xpath=//mat-dialog-container/div/div/app-product-details/mat-dialog-content/div/div[1]/div[2]/div[2]/p"
        )).hasText("1.99¤");
    }

    @Test
    void firstCustomerSeesBananaJuiceDetails() {
        page.navigate("/");
        checkBananaJuiceDetails();
    }

    @Disabled("Step B3: delete this line")
    @Test
    void secondCustomerSeesBananaJuiceDetails() {
        searchFor("juice");
        // This customer looks at Apple Juice first and closes it again.
        page.getByText("Apple Juice (1000ml)", new Page.GetByTextOptions().setExact(true)).click();
        page.getByRole(AriaRole.BUTTON, new Page.GetByRoleOptions().setName("Close Dialog")).click();
        assertThat(page.getByRole(AriaRole.DIALOG)).isHidden();    // wait until the dialog is closed
        checkBananaJuiceDetails();
    }
}
