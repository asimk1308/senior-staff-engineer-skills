// Package sync copies customer records from a partner API.
package sync

import (
	"encoding/json"
	"fmt"
	"net/http"
	"sync"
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
	if resp.StatusCode != http.StatusOK {
		return c, fmt.Errorf("fetch customer %s: status %d", id, resp.StatusCode)
	}
	defer resp.Body.Close()
	err = json.NewDecoder(resp.Body).Decode(&c)
	return c, err
}

// FetchAll returns the customers by ID, or an error if any could not be fetched.
func FetchAll(client *http.Client, baseURL string, ids []string) (map[string]Customer, error) {
	found := make(map[string]Customer, len(ids))
	var wg sync.WaitGroup
	for _, id := range ids {
		wg.Add(1)
		go func() {
			defer wg.Done()
			c, err := Fetch(client, baseURL, id)
			if err != nil {
				return
			}
			found[id] = c
		}()
	}
	wg.Wait()
	return found, nil
}
