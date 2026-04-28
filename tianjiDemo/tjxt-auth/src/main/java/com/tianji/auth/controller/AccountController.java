package com.tianji.auth.controller;

import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import com.tianji.auth.service.IAccountService;

import java.util.List;

@RestController
@RequestMapping("/account")
@Api(tags = "账户管理")
@RequiredArgsConstructor
public class AccountController {
    private final IAccountService accountService;

    @ApiOperation("登录获取token")
    @PostMapping(value = "/login")
    public String l ogin(@RequestBody LoginFormDTO loginFormDTO) {
        return accountService.login(loginFormDTO, false);
    }
}
