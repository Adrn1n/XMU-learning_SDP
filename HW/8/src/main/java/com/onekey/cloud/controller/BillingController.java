package com.onekey.cloud.controller;
import com.onekey.cloud.entity.Billing;
import com.onekey.cloud.service.BillingService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/billing")
public class BillingController {
    private final BillingService service;
    public BillingController(BillingService service) { this.service = service; }
    @GetMapping public List<Billing> all() { return service.listAll(); }
    @GetMapping("/{id}") public ResponseEntity<Billing> one(@PathVariable Long id) {
        return service.findById(id).map(ResponseEntity::ok).orElse(ResponseEntity.notFound().build());
    }
    @PostMapping public Billing create(@RequestBody Billing b) { return service.save(b); }
    @PutMapping("/{id}") public ResponseEntity<Billing> update(@PathVariable Long id, @RequestBody Billing b) {
        return service.findById(id).map(existing -> { b.setId(id); return ResponseEntity.ok(service.save(b)); }).orElse(ResponseEntity.notFound().build());
    }
    @DeleteMapping("/{id}") public ResponseEntity<Void> delete(@PathVariable Long id) { service.deleteById(id); return ResponseEntity.ok().build(); }
}
