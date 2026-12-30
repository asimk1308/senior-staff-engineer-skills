// Package sync copies customer records from a partner API.
package sync

import (
	"encoding/json"
	"net/http"
)

type Customer struct {
	ID   string `json:"id"`
	Name string `json:"name"`
}

// Fetch returns one customer.
func Fetch(client *http.Client, baseURL, id string) (Customer, error) {
	var c Customer
	resp, err := client.Get(baseURL + "/customers/" + id)
	if err != nil {
		return c, err
	}
	defer resp.Body.Close()
	err = json.NewDecoder(resp.Body).Decode(&c)
	return c, err
}
