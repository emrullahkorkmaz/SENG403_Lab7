package juicebar;

import static io.restassured.RestAssured.given;

import io.restassured.RestAssured;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;

/**
 * Part A. API tests: our tests talk to the real Juice Shop over HTTP. No browser.
 * The address comes from the environment variable JUICE_URL (default http://localhost:3000).
 */
class ApiTest {
    @BeforeAll
    static void setUp() {
        RestAssured.baseURI = JuiceShop.url();
    }

    @Test
    void searchAnswers() {
        given().queryParam("q", "apple")
        .when().get("/rest/products/search")
        .then().statusCode(200);
    }

    // Step A1: write searchFindsOnlyMatchingProducts() here.

    // Step A2: write the login tests here.

    // Step A3: write the quantity tests here.
}
