package main

import (
	"encoding/json"
	"log"
	"net/http"
)

type assignment struct {
	Parcel int    `json:"parcel"`
	Driver string `json:"driver"`
}

func main() {
	store := openStore()
	http.HandleFunc("POST /assignments", func(w http.ResponseWriter, r *http.Request) {
		var a assignment
		if err := json.NewDecoder(r.Body).Decode(&a); err != nil {
			http.Error(w, "bad request", http.StatusBadRequest)
			return
		}
		store.Save(a.Parcel, "with driver "+a.Driver)
	})
	http.HandleFunc("GET /parcels/{id}", func(w http.ResponseWriter, r *http.Request) {
		json.NewEncoder(w).Encode(store.Status(r.PathValue("id")))
	})
	log.Fatal(http.ListenAndServe(":8080", nil))
}
