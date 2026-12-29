package com.onekey.cloud.repository;
import com.onekey.cloud.entity.ApiKey;
import org.springframework.data.jpa.repository.JpaRepository;
public interface ApiKeyRepository extends JpaRepository<ApiKey, Long> {}
