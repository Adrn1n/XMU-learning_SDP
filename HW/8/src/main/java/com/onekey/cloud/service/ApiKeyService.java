package com.onekey.cloud.service;

import com.onekey.cloud.entity.ApiKey;
import com.onekey.cloud.repository.ApiKeyRepository;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class ApiKeyService {
    private final ApiKeyRepository repo;

    public ApiKeyService(ApiKeyRepository repo) {
        this.repo = repo;
    }

    public List<ApiKey> listAll() { return repo.findAll(); }
    public Optional<ApiKey> findById(Long id) { return repo.findById(id); }
    public ApiKey save(ApiKey obj) { return repo.save(obj); }
    public void deleteById(Long id) { repo.deleteById(id); }
}
