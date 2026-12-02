# Go: a function and its example test

Start in an empty directory with Go available. Run
`GOTOOLCHAIN=local go mod init example.com/greeting` there, then put the
function in `greet.go`.

```go
package greeting

import "strings"

func Greet(name string) string {
    name = strings.TrimSpace(name)
    if name == "" {
        return "Hello"
    }
    return "Hello, " + name
}
```

Put this executable documentation in `example_test.go`:

```go
package greeting

import "fmt"

func ExampleGreet() {
    fmt.Println(Greet("Ada"))
    // Output: Hello, Ada
}
```

`go test` checks the output comment. With a local module and cached dependencies,
`GOTOOLCHAIN=local GOPROXY=off go test ./...` requires no downloads.

Use `GOTOOLCHAIN=local GOPROXY=off go doc fmt.Printf` to read the installed
standard library's documentation offline. Substitute `io.Reader` for an
interface or `net/http` for a package. To read a complete example and its
expected output, open `nvim "$(go env GOROOT)/src/fmt/example_test.go"`.
