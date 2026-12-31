package shipping

import "encoding/json"

type orderCreated struct {
	ID  int64  `json:"id"`
	SKU string `json:"sku"`
}

// HandleOrderCreated books a parcel for each order.created message.
func HandleOrderCreated(body []byte) error {
	var event orderCreated
	if err := json.Unmarshal(body, &event); err != nil {
		return err
	}
	return bookParcel(event.ID, event.SKU)
}
