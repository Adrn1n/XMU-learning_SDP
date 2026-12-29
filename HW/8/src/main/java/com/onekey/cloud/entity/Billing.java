package com.onekey.cloud.entity;

import jakarta.persistence.*;

import java.math.BigDecimal;
import java.time.Instant;
import java.time.LocalDate;


@Entity
@Table(name = "billing")
public class Billing {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "user_id", nullable = false)
    private User user;

    @Column(name = "billing_period", nullable = false)
    private LocalDate billingPeriod;

    @Column(name = "request_count", nullable = false)
    private Integer requestCount;

    @Column(name = "total_cost", nullable = false, precision = 10, scale = 4)
    private BigDecimal totalCost;

    @Column(length = 20, nullable = false)
    private String status = "pending";

    @Column(name = "paid_at")
    private Instant paidAt;

    @Column(name = "created_at", updatable = false, insertable = false)
    private Instant createdAt;
    public Long getId() { return this.id; }
    public void setId(Long id) { this.id = id; }
    public User getUser() { return this.user; }
    public void setUser(User user) { this.user = user; }
    public LocalDate getBillingPeriod() { return this.billingPeriod; }
    public void setBillingPeriod(LocalDate billingPeriod) { this.billingPeriod = billingPeriod; }
    public Integer getRequestCount() { return this.requestCount; }
    public void setRequestCount(Integer requestCount) { this.requestCount = requestCount; }
    public BigDecimal getTotalCost() { return this.totalCost; }
    public void setTotalCost(BigDecimal totalCost) { this.totalCost = totalCost; }
    public Instant getPaidAt() { return this.paidAt; }
    public void setPaidAt(Instant paidAt) { this.paidAt = paidAt; }
    public Instant getCreatedAt() { return this.createdAt; }
    public void setCreatedAt(Instant createdAt) { this.createdAt = createdAt; }
}
