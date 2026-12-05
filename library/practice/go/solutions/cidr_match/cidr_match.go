package cidrmatch

import "net/netip"

func InSubnet(prefixStr, ipStr string) bool {
	p, err := netip.ParsePrefix(prefixStr)
	if err != nil {
		return false
	}
	a, err := netip.ParseAddr(ipStr)
	if err != nil {
		return false
	}
	return p.Contains(a)
}
