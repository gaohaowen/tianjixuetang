# Lombok @RequiredArgsConstructor 与 final 关键字

## @RequiredArgsConstructor 作用

**自动生成构造方法**，为所有 `final` 修饰的字段生成构造器注入代码。

### 对比示例

**不用 Lombok（手写）：**
```java
@Service
public class AccountService {
    private final UserMapper userMapper;
    private final RedisTemplate redisTemplate;
    
    // 手写构造方法
    public AccountService(UserMapper userMapper, RedisTemplate redisTemplate) {
        this.userMapper = userMapper;
        this.redisTemplate = redisTemplate;
    }
}
```

**用 Lombok（简洁）：**
```java
@Service
@RequiredArgsConstructor
public class AccountService {
    private final UserMapper userMapper;
    private final RedisTemplate redisTemplate;
    // 自动生成构造方法
}
```

## 为什么要用 final？

| 原因 | 说明 |
|------|------|
| **@RequiredArgsConstructor 要求** | 只给 `final` 字段生成构造方法 |
| **不可变性** | 依赖注入后不应该被修改 |
| **线程安全** | final 字段天然线程安全 |

## final 影响事务吗？

**不影响！**

事务由 Spring AOP 实现，和字段是否 `final` 无关：

```java
@Transactional
public class AccountServiceImpl implements IAccountService {
    @Override
    public void transfer() {
        // 事务正常生效！
    }
}
```

## 什么情况下 final 会影响 AOP？

| 情况 | 是否影响 AOP/事务 | 原因 |
|------|------------------|------|
| `private final Service service` | ✅ 不影响 | 字段 final 没问题 |
| `final` 方法 | ❌ 影响 | AOP 无法代理 final 方法 |
| `final` 类 | ❌ 影响 | AOP 无法继承 final 类 |

## 最佳实践

```java
@Service
@RequiredArgsConstructor
public class UserServiceImpl implements IUserService {
    
    // ✅ 推荐：final + @RequiredArgsConstructor
    private final UserMapper userMapper;
    private final RedisTemplate redisTemplate;
    private final RabbitTemplate rabbitTemplate;
    
    // 不需要写构造方法，Lombok 自动生成
}
```

## 总结

1. `@RequiredArgsConstructor` 让代码更简洁
2. `final` 字段保证依赖不可变
3. 字段 `final` **不影响** Spring 事务
4. 避免方法和类加 `final`，否则影响 AOP 代理
