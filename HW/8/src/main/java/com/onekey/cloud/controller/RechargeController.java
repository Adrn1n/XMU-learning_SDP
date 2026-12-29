package com.onekey.cloud.controller;
import com.onekey.cloud.entity.Recharge;
import com.onekey.cloud.service.RechargeService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/recharges")
public class RechargeController {
    private final RechargeService service;
    public RechargeController(RechargeService service) { this.service = service; }
    @GetMapping public List<Recharge> all() { return service.listAll(); }
    @GetMapping("/{id}") public ResponseEntity<Recharge> one(@PathVariable Long id) {
        return service.findById(id).map(ResponseEntity::ok).orElse(ResponseEntity.notFound().build());
    }
    @PostMapping public Recharge create(@RequestBody Recharge r) { return service.save(r); }
    @PutMapping("/{id}") public ResponseEntity<Recharge> update(@PathVariable Long id, @RequestBody Recharge r) {
        return service.findById(id).map(existing -> { r.setId(id); return ResponseEntity.ok(service.save(r)); }).orElse(ResponseEntity.notFound().build());
    }
    @DeleteMapping("/{id}") public ResponseEntity<Void> delete(@PathVariable Long id) { service.deleteById(id); return ResponseEntity.ok().build(); }
}
