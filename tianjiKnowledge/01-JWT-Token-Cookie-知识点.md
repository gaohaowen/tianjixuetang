# JWT Token 与 Cookie 知识点

## 1. Cookie Builder 选项

| 选项 | 说明 |
|------|------|
| **Normal JWT Token** | 普通访问令牌，短期有效（2小时）|
| **Refresh Token** | 刷新令牌，长期有效（7天）|
| **Remember Me** | 勾选后延长 Token 有效期 |
| **Set Token Only** | 只设置 Token，不设置 Cookie |

## 2. Token 有效期

- **不选 Remember Me**: 2小时有效
- **选择 Remember Me**: 7天有效
- **Refresh Token**: 7天内可用，用于获取新的 Access Token

## 3. Token 流程

```
登录成功
    ↓
后端返回: accessToken + refreshToken
    ↓
前端存储: localStorage.setItem("accessToken", token)
    ↓
每次请求: axios.interceptors.request.use(
            config => {
              config.headers.Authorization = "Bearer " + accessToken
              return config
            }
          )
```

## 4. Token 刷新机制

```
请求 API
    ↓
Token 过期 (401)
    ↓
用 refreshToken 调刷新接口
    ↓
获取新的 accessToken
    ↓
重试原请求
```

## 5. 前端存储位置

| 存储方式 | 位置 | 特点 |
|---------|------|------|
| **localStorage** | 浏览器本地 | 永久存储，需手动清理 |
| **sessionStorage** | 浏览器会话 | 关闭标签页即失效 |
| **Cookie** | 浏览器 Cookie | 可设置 httpOnly，更安全 |

## 6. 关键配置

### CookieBuilder 配置
```java
CookieBuilder cookieBuilder = new CookieBuilder()
    .name("token")
    .value(jwtToken)
    .maxAge(rememberMe ? 7 * 24 * 3600 : 2 * 3600)  // 7天或2小时
    .httpOnly(true)  // 防止 XSS 攻击
    .secure(true);   // 只在 HTTPS 传输
```

### Token Only 模式
- 只返回 Token，不写入 Cookie
- 前端自行处理 Token 存储
- 适用于前后端分离、移动端等场景

## 7. 安全建议

1. **Access Token** 设置较短有效期（2小时）
2. **Refresh Token** 设置较长有效期（7天），但只能用于刷新
3. **Remember Me** 选项让用户自主选择
4. **HttpOnly Cookie** 防止 XSS 攻击
5. **Secure Cookie** 只在 HTTPS 传输
