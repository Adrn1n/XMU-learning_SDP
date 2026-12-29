package com.onekey.cloud.service;

import com.onekey.cloud.entity.Recharge;
import com.onekey.cloud.repository.RechargeRepository;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class RechargeService {
    private final RechargeRepository repo;

    public RechargeService(RechargeRepository repo) {
        this.repo = repo;
    }

    public List<Recharge> listAll() { return repo.findAll(); }
    public Optional<Recharge> findById(Long id) { return repo.findById(id); }
    public Recharge save(Recharge obj) { return repo.save(obj); }
    public void deleteById(Long id) { repo.deleteById(id); }
}
