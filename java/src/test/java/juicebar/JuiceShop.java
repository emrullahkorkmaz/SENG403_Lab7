package juicebar;

import static io.restassured.RestAssured.given;

import io.restassured.http.ContentType;
import io.restassured.path.json.JsonPath;
import java.util.Map;
import java.util.UUID;

/** Shared helpers for the tests. You do not need to change this file. */
final class JuiceShop {
    private JuiceShop() { }

    /** The address of Juice Shop: environment variable JUICE_URL or http://localhost:3000. */
    static String url() {
        String url = System.getenv().getOrDefault("JUICE_URL", "http://localhost:3000");
        return url.endsWith("/") ? url.substring(0, url.length() - 1) : url;
    }

    /** A new customer with its own login token and basket. */
    record Customer(String email, String password, String token, int basketId) { }

    /** Registers a new customer through the API and logs in. Every test can have its own customer and basket. */
    static Customer newCustomer() {
        String email = "lab7-" + UUID.randomUUID().toString().substring(0, 10) + "@test.local";
        String password = "Lab7-secret!";
        given().contentType(ContentType.JSON)
                .body(Map.of("email", email, "password", password, "passwordRepeat", password))
                .post(url() + "/api/Users").then().statusCode(201);
        JsonPath auth = given().contentType(ContentType.JSON)
                .body(Map.of("email", email, "password", password))
                .post(url() + "/rest/user/login").then().statusCode(200)
                .extract().jsonPath();
        return new Customer(email, password, auth.getString("authentication.token"), auth.getInt("authentication.bid"));
    }
}
