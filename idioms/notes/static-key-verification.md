# Verifying statically keyed behavior

This development-only example supports [OI-001](../OI-001.md#applying-the-same-behavioral-promise-to-static-keys) and [OI-061](../OI-061.md#testing-keyed-behavior). It isolates key selection and HTML escaping. `Pages` stands in for the template facade; this is not a login implementation, a claim that authentication is safe, or a test of generated `Template2` code. The equal signatures are deliberate so a type check cannot detect the swapped pages.

Save as `keyed_page_oracle.ok`:

~~~typescript
module keyed_page_oracle;

import "html/entities" take EscapedHtml;
import "io/stdout" take Stdout;

object Pages {
    Pages();

    render(=> "auth/login", email, password is string) is string {
        "<h1>Sign in</h1><p>" + EscapedHtml(origin: email, quotes: false).string() + "</p>";
    }

    render(=> "auth/recover", email, password is string) is string {
        "<h1>Recover access</h1><p>" + EscapedHtml(origin: email, quotes: false).string() + "</p>";
    }
}

main() is int {
    let email = "ada<&@example.org";
    let password = "fixture-only-password";
    let pages = Pages();
    Stdout().writeln(pages.render(=> "auth/login", :email, :password));
    Stdout().writeln(pages.render(=> "auth/recover", :email, :password));
    0;
}
~~~

Expected output, including line order:

~~~text
<h1>Sign in</h1><p>ada&lt;&amp;@example.org</p>
<h1>Recover access</h1><p>ada&lt;&amp;@example.org</p>
~~~

With a compatible development compiler and matching standard library selected, run `okkama check keyed_page_oracle.ok` and `okkama run keyed_page_oracle.ok`. Compare the entire output with the expectation above and verify that it never contains `fixture-only-password`. No real credential belongs in this test.

| Control | Independent expectation |
| --- | --- |
| Swap the two action bodies without changing their declarations | `check` succeeds. Execution succeeds but the sign-in and recovery markers appear in the opposite order, violating the oracle. |
| Call `"auth/unknown"` in place of `"auth/login"` | `check` rejects the unknown key. |
| Omit `:email` from the sign-in call | `check` rejects the missing required argument for the selected variant; it does not choose another variant. |

## Verification record

On 2026-12-20 the normal program and all three controls behaved as above with a macOS arm64 debug snapshot identifying itself as Okkama 0.13.0-dev, core HEAD `12d0c3c31914c42ab87f01e1fc42e2450c2de343`, tree **modified**, Rust 1.100.1. CLI SHA-256: `b38c33ea96d77fb1009bc4c171c077e6559a76ac49bbd6e8839b94ab880e0ed2`. The worktree standard library used for the check had no local changes under `std/` and its Git tree ID was `15376fabc7d4bba27073d65bbcb152207c27ba47`. This verifies that snapshot, not a clean build of the named commit, the generator integration, or a release. The stable Okkama 0.12.1 compiler rejects the new declaration syntax. The stable corpus and its gates are unchanged.
