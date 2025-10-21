package graph

import (
	"sync"
	"time"
)

type Resolver struct {
	mu            sync.RWMutex
	lastPingTime  *time.Time
	subscribers   map[string]chan time.Time
	subscribersMu sync.RWMutex
}

func NewResolver() *Resolver {
	return &Resolver{
		subscribers: make(map[string]chan time.Time),
	}
}

func (r *Resolver) GetLastPing() *time.Time {
	r.mu.RLock()
	defer r.mu.RUnlock()
	return r.lastPingTime
}

func (r *Resolver) UpdatePing(t time.Time) {
	r.mu.Lock()
	r.lastPingTime = &t
	r.mu.Unlock()

	r.broadcastPing(t)
}

func (r *Resolver) broadcastPing(t time.Time) {
	r.subscribersMu.RLock()
	defer r.subscribersMu.RUnlock()

	for _, ch := range r.subscribers {
		select {
		case ch <- t:
		default:
		}
	}
}

func (r *Resolver) Subscribe(id string) <-chan time.Time {
	r.subscribersMu.Lock()
	defer r.subscribersMu.Unlock()

	ch := make(chan time.Time, 1)
	r.subscribers[id] = ch
	return ch
}

func (r *Resolver) Unsubscribe(id string) {
	r.subscribersMu.Lock()
	defer r.subscribersMu.Unlock()

	if ch, ok := r.subscribers[id]; ok {
		close(ch)
		delete(r.subscribers, id)
	}
}