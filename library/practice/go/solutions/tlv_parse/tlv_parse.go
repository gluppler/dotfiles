package tlvparse

func FirstValue(pkt []byte) (byte, []byte, bool) {
	if len(pkt) < 2 {
		return 0, nil, false
	}
	n := int(pkt[1])
	if len(pkt) < 2+n {
		return 0, nil, false
	}
	return pkt[0], pkt[2 : 2+n], true
}
