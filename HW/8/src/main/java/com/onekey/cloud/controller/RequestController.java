package com.onekey.cloud.controller;
import com.onekey.cloud.entity.Request;
import com.onekey.cloud.service.RequestService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;
@RestController
@RequestMapping("/api/requests")
public class RequestController {
    private final RequestService service;
    public RequestController(RequestService service) { this.service = service; }
    @GetMapping public List<Request> all() { return service.listAll(); }
    @GetMapping("/{id}") public ResponseEntity<Request> one(@PathVariable Long id) {
        return service.findById(id).map(ResponseEntity::ok).orElse(ResponseEntity.notFound().build());
    }
    @PostMapping public Request create(@RequestBody Request r) { return service.save(r); }
    @PutMapping("/{id}") public ResponseEntity<Request> update(@PathVariable Long id, @RequestBody Request r) {
        return service.findById(id).map(existing -> { r.setId(id); return ResponseEntity.ok(service.save(r)); }).orElse(ResponseEntity.notFound().build());
    }
    @DeleteMapping("/{id}") public ResponseEntity<Void> delete(@PathVariable Long id) { service.deleteById(id); return ResponseEntity.ok().build(); }
}
