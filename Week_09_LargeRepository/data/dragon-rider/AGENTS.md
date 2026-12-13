# Dragon Rider

Dragon Rider is a Java feature-toggle library. The root Maven POM defines a multi-module build; `.java-version` records Java 8.

## Structure

- `dragon-rider-core` contains the core library.
- `dragon-rider-store-*` modules provide storage integrations; other modules add Spring, security, strategy, JSON, web, and API integrations.
- `dragon-rider-test` provides test support. Modules keep code and resources under their own `src/` trees; the root `src/license/` holds license text.

## Build and test

Use JDK 8 and Maven. From this directory, run `mvn test` to build the reactor and run tests, or `mvn package` to package its modules. The root POM targets Java 8 and configures Maven Surefire for tests.
