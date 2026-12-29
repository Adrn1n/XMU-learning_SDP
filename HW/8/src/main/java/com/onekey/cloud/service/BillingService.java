package com.onekey.cloud.service;

import com.onekey.cloud.entity.Billing;
import com.onekey.cloud.repository.BillingRepository;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class BillingService {
    private final BillingRepository repo;

    public BillingService(BillingRepository repo) {
        this.repo = repo;
    }

    public List<Billing> listAll() { return repo.findAll(); }
    public Optional<Billing> findById(Long id) { return repo.findById(id); }
    public Billing save(Billing obj) { return repo.save(obj); }
    public void deleteById(Long id) { repo.deleteById(id); }
}
