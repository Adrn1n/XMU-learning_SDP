package com.onekey.cloud.service;

import com.onekey.cloud.entity.Request;
import com.onekey.cloud.repository.RequestRepository;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class RequestService {
    private final RequestRepository repo;

    public RequestService(RequestRepository repo) {
        this.repo = repo;
    }

    public List<Request> listAll() { return repo.findAll(); }
    public Optional<Request> findById(Long id) { return repo.findById(id); }
    public Request save(Request obj) { return repo.save(obj); }
    public void deleteById(Long id) { repo.deleteById(id); }
}
