package com.onekey.cloud.controller;
import com.onekey.cloud.entity.AccountPool;
import com.onekey.cloud.service.AccountPoolService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/account-pool")
public class AccountPoolController {
    private final AccountPoolService service;
    public AccountPoolController(AccountPoolService service) { this.service = service; }
    @GetMapping public List<AccountPool> all() { return service.listAll(); }
    @GetMapping("/{id}") public ResponseEntity<AccountPool> one(@PathVariable Long id) {
        return service.findById(id).map(ResponseEntity::ok).orElse(ResponseEntity.notFound().build());
    }
    @PostMapping public AccountPool create(@RequestBody AccountPool pool) { return service.save(pool); }
    @PutMapping("/{id}") public ResponseEntity<AccountPool> update(@PathVariable Long id, @RequestBody AccountPool pool) {
        return service.findById(id).map(existing -> { pool.setId(id); return ResponseEntity.ok(service.save(pool)); }).orElse(ResponseEntity.notFound().build());
    }
    @DeleteMapping("/{id}") public ResponseEntity<Void> delete(@PathVariable Long id) { service.deleteById(id); return ResponseEntity.ok().build(); }
}
