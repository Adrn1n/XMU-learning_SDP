package com.onekey.cloud.service;

import com.onekey.cloud.entity.AccountPool;
import com.onekey.cloud.repository.AccountPoolRepository;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class AccountPoolService {
    private final AccountPoolRepository repo;

    public AccountPoolService(AccountPoolRepository repo) {
        this.repo = repo;
    }

    public List<AccountPool> listAll() { return repo.findAll(); }
    public Optional<AccountPool> findById(Long id) { return repo.findById(id); }
    public AccountPool save(AccountPool obj) { return repo.save(obj); }
    public void deleteById(Long id) { repo.deleteById(id); }
}
