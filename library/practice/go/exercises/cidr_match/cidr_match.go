// I AM NOT DONE
package cidrmatch

import "net/netip"

func InSubnet(prefixStr, ipStr string) bool {
	_, _ = netip.ParsePrefix(prefixStr)
	_ = ipStr
	return false
}
