package com.onekey.cloud.controller;
import com.onekey.cloud.entity.ApiKey;
import com.onekey.cloud.service.ApiKeyService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/api-keys")
public class ApiKeyController {
    private final ApiKeyService service;
    public ApiKeyController(ApiKeyService service) { this.service = service; }
    @GetMapping public List<ApiKey> all() { return service.listAll(); }
    @GetMapping("/{id}") public ResponseEntity<ApiKey> one(@PathVariable Long id) {
        return service.findById(id).map(ResponseEntity::ok).orElse(ResponseEntity.notFound().build());
    }
    @PostMapping public ApiKey create(@RequestBody ApiKey key) { return service.save(key); }
    @PutMapping("/{id}") public ResponseEntity<ApiKey> update(@PathVariable Long id, @RequestBody ApiKey key) {
        return service.findById(id).map(existing -> { key.setId(id); return ResponseEntity.ok(service.save(key)); }).orElse(ResponseEntity.notFound().build());
    }
    @DeleteMapping("/{id}") public ResponseEntity<Void> delete(@PathVariable Long id) { service.deleteById(id); return ResponseEntity.ok().build(); }
}
