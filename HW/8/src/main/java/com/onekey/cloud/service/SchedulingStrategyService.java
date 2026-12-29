package com.onekey.cloud.service;

import com.onekey.cloud.entity.SchedulingStrategy;
import com.onekey.cloud.repository.SchedulingStrategyRepository;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class SchedulingStrategyService {
    private final SchedulingStrategyRepository repo;

    public SchedulingStrategyService(SchedulingStrategyRepository repo) {
        this.repo = repo;
    }

    public List<SchedulingStrategy> listAll() { return repo.findAll(); }
    public Optional<SchedulingStrategy> findById(Long id) { return repo.findById(id); }
    public SchedulingStrategy save(SchedulingStrategy obj) { return repo.save(obj); }
    public void deleteById(Long id) { repo.deleteById(id); }
}
