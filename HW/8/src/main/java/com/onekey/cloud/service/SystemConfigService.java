package com.onekey.cloud.service;

import com.onekey.cloud.entity.SystemConfig;
import com.onekey.cloud.repository.SystemConfigRepository;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class SystemConfigService {
    private final SystemConfigRepository repo;

    public SystemConfigService(SystemConfigRepository repo) {
        this.repo = repo;
    }

    public List<SystemConfig> listAll() { return repo.findAll(); }
    public Optional<SystemConfig> findById(Long id) { return repo.findById(id); }
    public SystemConfig save(SystemConfig obj) { return repo.save(obj); }
    public void deleteById(Long id) { repo.deleteById(id); }
}
