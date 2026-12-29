package com.onekey.cloud.entity;

import jakarta.persistence.*;

import java.time.Instant;


@Entity
@Table(name = "account_pool")
public class AccountPool {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "account_type", nullable = false, length = 50)
    private String accountType;

    @Column(name = "account_id", nullable = false, length = 100)
    private String accountId;

    @Column(nullable = false, columnDefinition = "JSONB")
    private String credentials; // JSONB mapped as String for simplicity

    @Column(length = 20, nullable = false)
    private String status = "active";

    @Column(name = "usage_quota")
    private Integer usageQuota = 0;

    @Column(name = "used_quota")
    private Integer usedQuota = 0;

    @Column(name = "created_at", updatable = false, insertable = false)
    private Instant createdAt;

    @Column(name = "updated_at", insertable = false, updatable = false)
    private Instant updatedAt;
    public Long getId() { return this.id; }
    public void setId(Long id) { this.id = id; }
    public String getAccountType() { return this.accountType; }
    public void setAccountType(String accountType) { this.accountType = accountType; }
    public String getAccountId() { return this.accountId; }
    public void setAccountId(String accountId) { this.accountId = accountId; }
    public String getCredentials() { return this.credentials; }
    public void setCredentials(String credentials) { this.credentials = credentials; }
    public Instant getCreatedAt() { return this.createdAt; }
    public void setCreatedAt(Instant createdAt) { this.createdAt = createdAt; }
    public Instant getUpdatedAt() { return this.updatedAt; }
    public void setUpdatedAt(Instant updatedAt) { this.updatedAt = updatedAt; }
}
