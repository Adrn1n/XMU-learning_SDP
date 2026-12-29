package com.onekey.cloud.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1")
public class GatewayController {

    @PostMapping("/chat/completions")
    public ResponseEntity<String> proxyChat(@RequestBody String body,
                                           @RequestHeader(value = "Authorization", required = false) String auth) {
        // 聚合网关：接收请求，路由到不同供应商（OpenAI, Anthropic, Gemini 等）
        String response = "{\"id\":\"ok\",\"object\":\"chat.completion\",\"created\":\"now\",\"model\":\"claude-sonnet-4\",\"choices\":[{\"message\":{\"role\":\"assistant\",\"content\":\"聚合网关已接收请求，后续将路由至对应模型供应商。\"}}]}";
        return ResponseEntity.ok(response);
    }

    @GetMapping("/health")
    public ResponseEntity<String> health() {
        return ResponseEntity.ok("{\"status\":\"up\",\"service\":\"OneKey 聚合云\",\"version\":\"v1\"}");
    }

    @GetMapping("/models")
    public ResponseEntity<String> listModels() {
        return ResponseEntity.ok("{\"models\":[\"claude-sonnet-4\",\"gpt-4o\",\"gemini-1.5-pro\",\"llama-3.1-70b\",\"mistral-large\",\"deepseek-coder\"]}");
    }
}
