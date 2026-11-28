package main

import (
	"bufio"
	"cmp"
	"fmt"
	"os"
	"strings"
)

func digits(s string) bool {
	if s == "" {
		return false
	}
	for i := 0; i < len(s); i++ {
		if s[i] < '0' || s[i] > '9' {
			return false
		}
	}
	return true
}
func numOk(s string) bool { return digits(s) && (s == "0" || s[0] != '0') }
func identOk(s string) bool {
	if s == "" {
		return false
	}
	for i := 0; i < len(s); i++ {
		c := s[i]
		if !((c >= '0' && c <= '9') || (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') || c == '-') {
			return false
		}
	}
	return true
}
func cmpNum(a, b string) int {
	if len(a) != len(b) {
		return cmp.Compare(len(a), len(b))
	}
	return strings.Compare(a, b)
}
func cmpIdent(a, b string) int {
	da, db := digits(a), digits(b)
	if da && db {
		return cmpNum(a, b)
	}
	if da {
		return -1
	}
	if db {
		return 1
	}
	return strings.Compare(a, b)
}
func parse(s string) ([]string, []string, bool) {
	rest, build, _ := strings.Cut(s, "+")
	if build != "" {
		for _, p := range strings.Split(build, ".") {
			if !identOk(p) {
				return nil, nil, false
			}
		}
	} else if strings.Contains(s, "+") {
		return nil, nil, false
	}
	core, pre, _ := strings.Cut(rest, "-")
	if strings.Contains(rest, "-") && pre == "" {
		return nil, nil, false
	}
	parts := strings.Split(core, ".")
	if len(parts) != 3 {
		return nil, nil, false
	}
	for _, p := range parts {
		if !numOk(p) {
			return nil, nil, false
		}
	}
	var preV []string
	if strings.Contains(rest, "-") {
		preV = strings.Split(pre, ".")
		for _, p := range preV {
			if !identOk(p) || (digits(p) && !numOk(p)) {
				return nil, nil, false
			}
		}
	}
	return parts, preV, true
}
func compare(aCore, aPre, bCore, bPre []string) int {
	for i := 0; i < 3; i++ {
		if c := cmpNum(aCore[i], bCore[i]); c != 0 {
			return c
		}
	}
	if len(aPre) == 0 && len(bPre) == 0 {
		return 0
	}
	if len(aPre) == 0 {
		return 1
	}
	if len(bPre) == 0 {
		return -1
	}
	for i := 0; i < len(aPre) && i < len(bPre); i++ {
		if c := cmpIdent(aPre[i], bPre[i]); c != 0 {
			return c
		}
	}
	return cmp.Compare(len(aPre), len(bPre))
}
func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Buffer(make([]byte, 1024*1024), 1024*1024)
	for sc.Scan() {
		line := sc.Text()
		p := strings.Split(line, " ")
		if len(p) != 3 || p[0] != "cmp" {
			fmt.Println("ERR bad_request")
			continue
		}
		aCore, aPre, okA := parse(p[1])
		bCore, bPre, okB := parse(p[2])
		if !okA {
			fmt.Println("ERR invalid_a")
			continue
		}
		if !okB {
			fmt.Println("ERR invalid_b")
			continue
		}
		fmt.Printf("OK %d\n", compare(aCore, aPre, bCore, bPre))
	}
}
