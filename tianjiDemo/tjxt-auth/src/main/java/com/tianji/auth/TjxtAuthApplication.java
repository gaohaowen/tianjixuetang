package com.tianji.tjxtauth;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class TjxtAuthApplication {

    public static void main(String[] args) {
        SpringApplication.run(TjxtAuthApplication.class, args);
        Environment env = app.run(args).getEnvironment();
        System.out.println(env);
        String protocol = "http";
        if(env.getProperty("server.ssl.key-store") != null) {
            protocol = "https";
        }
        log.info("protocol: {}", protocol);
    }

}
