package com.onekey.cloud.controller;
import com.onekey.cloud.entity.SystemConfig;
import com.onekey.cloud.service.SystemConfigService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/system-config")
public class SystemConfigController {
    private final SystemConfigService service;
    public SystemConfigController(SystemConfigService service) { this.service = service; }
    @GetMapping public List<SystemConfig> all() { return service.listAll(); }
    @GetMapping("/{id}") public ResponseEntity<SystemConfig> one(@PathVariable Long id) {
        return service.findById(id).map(ResponseEntity::ok).orElse(ResponseEntity.notFound().build());
    }
    @PostMapping public SystemConfig create(@RequestBody SystemConfig s) { return service.save(s); }
    @PutMapping("/{id}") public ResponseEntity<SystemConfig> update(@PathVariable Long id, @RequestBody SystemConfig s) {
        return service.findById(id).map(existing -> { s.setId(id); return ResponseEntity.ok(service.save(s)); }).orElse(ResponseEntity.notFound().build());
    }
    @DeleteMapping("/{id}") public ResponseEntity<Void> delete(@PathVariable Long id) { service.deleteById(id); return ResponseEntity.ok().build(); }
}
