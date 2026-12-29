package com.onekey.cloud.controller;
import com.onekey.cloud.entity.SchedulingStrategy;
import com.onekey.cloud.service.SchedulingStrategyService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/scheduling-strategies")
public class SchedulingStrategyController {
    private final SchedulingStrategyService service;
    public SchedulingStrategyController(SchedulingStrategyService service) { this.service = service; }
    @GetMapping public List<SchedulingStrategy> all() { return service.listAll(); }
    @GetMapping("/{id}") public ResponseEntity<SchedulingStrategy> one(@PathVariable Long id) {
        return service.findById(id).map(ResponseEntity::ok).orElse(ResponseEntity.notFound().build());
    }
    @PostMapping public SchedulingStrategy create(@RequestBody SchedulingStrategy s) { return service.save(s); }
    @PutMapping("/{id}") public ResponseEntity<SchedulingStrategy> update(@PathVariable Long id, @RequestBody SchedulingStrategy s) {
        return service.findById(id).map(existing -> { s.setId(id); return ResponseEntity.ok(service.save(s)); }).orElse(ResponseEntity.notFound().build());
    }
    @DeleteMapping("/{id}") public ResponseEntity<Void> delete(@PathVariable Long id) { service.deleteById(id); return ResponseEntity.ok().build(); }
}
