package com.onekey.cloud.entity;

import jakarta.persistence.*;

import java.time.Instant;


@Entity
@Table(name = "requests")
public class Request {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "api_key_id", nullable = false)
    private ApiKey apiKey;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "account_pool_id", nullable = false)
    private AccountPool accountPool;

    @Column(name = "request_method", nullable = false, length = 10)
    private String requestMethod;

    @Column(name = "request_url", nullable = false, columnDefinition = "TEXT")
    private String requestUrl;

    @Column(name = "request_headers", columnDefinition = "JSONB")
    private String requestHeaders;

    @Column(name = "request_body", columnDefinition = "JSONB")
    private String requestBody;

    @Column(name = "response_status")
    private Integer responseStatus;

    @Column(name = "response_headers", columnDefinition = "JSONB")
    private String responseHeaders;

    @Column(name = "response_body", columnDefinition = "JSONB")
    private String responseBody;

    @Column(name = "response_time_ms")
    private Integer responseTimeMs;

    @Column(name = "cost", precision = 10, scale = 4)
    private java.math.BigDecimal cost;

    @Column(name = "created_at", updatable = false, insertable = false)
    private Instant createdAt;
    public Long getId() { return this.id; }
    public void setId(Long id) { this.id = id; }
    public ApiKey getApiKey() { return this.apiKey; }
    public void setApiKey(ApiKey apiKey) { this.apiKey = apiKey; }
    public AccountPool getAccountPool() { return this.accountPool; }
    public void setAccountPool(AccountPool accountPool) { this.accountPool = accountPool; }
    public String getRequestMethod() { return this.requestMethod; }
    public void setRequestMethod(String requestMethod) { this.requestMethod = requestMethod; }
    public String getRequestUrl() { return this.requestUrl; }
    public void setRequestUrl(String requestUrl) { this.requestUrl = requestUrl; }
    public String getRequestHeaders() { return this.requestHeaders; }
    public void setRequestHeaders(String requestHeaders) { this.requestHeaders = requestHeaders; }
    public String getRequestBody() { return this.requestBody; }
    public void setRequestBody(String requestBody) { this.requestBody = requestBody; }
    public Integer getResponseStatus() { return this.responseStatus; }
    public void setResponseStatus(Integer responseStatus) { this.responseStatus = responseStatus; }
    public String getResponseHeaders() { return this.responseHeaders; }
    public void setResponseHeaders(String responseHeaders) { this.responseHeaders = responseHeaders; }
    public String getResponseBody() { return this.responseBody; }
    public void setResponseBody(String responseBody) { this.responseBody = responseBody; }
    public Integer getResponseTimeMs() { return this.responseTimeMs; }
    public void setResponseTimeMs(Integer responseTimeMs) { this.responseTimeMs = responseTimeMs; }
    public java.math.BigDecimal getCost() { return this.cost; }
    public void setCost(java.math.BigDecimal cost) { this.cost = cost; }
    public Instant getCreatedAt() { return this.createdAt; }
    public void setCreatedAt(Instant createdAt) { this.createdAt = createdAt; }
}
