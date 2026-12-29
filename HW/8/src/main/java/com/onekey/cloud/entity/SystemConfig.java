package com.onekey.cloud.entity;

import jakarta.persistence.*;

import java.time.Instant;


@Entity
@Table(name = "system_config")
public class SystemConfig {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "config_key", nullable = false, unique = true, length = 100)
    private String configKey;

    @Column(name = "config_value", nullable = false, columnDefinition = "JSONB")
    private String configValue;

    private String description;

    @Column(name = "updated_at", insertable = false, updatable = false)
    private Instant updatedAt;
    public Long getId() { return this.id; }
    public void setId(Long id) { this.id = id; }
    public String getConfigKey() { return this.configKey; }
    public void setConfigKey(String configKey) { this.configKey = configKey; }
    public String getConfigValue() { return this.configValue; }
    public void setConfigValue(String configValue) { this.configValue = configValue; }
    public String getDescription() { return this.description; }
    public void setDescription(String description) { this.description = description; }
    public Instant getUpdatedAt() { return this.updatedAt; }
    public void setUpdatedAt(Instant updatedAt) { this.updatedAt = updatedAt; }
}
