package com.labshare.config;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.LinkedHashMap;
import java.util.Map;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.env.EnvironmentPostProcessor;
import org.springframework.core.env.ConfigurableEnvironment;
import org.springframework.core.env.MapPropertySource;

/** Loads the project .env before configuration properties are bound. */
public final class DotEnvEnvironmentPostProcessor implements EnvironmentPostProcessor {
    @Override public void postProcessEnvironment(ConfigurableEnvironment environment, SpringApplication application) {
        Path env = Path.of(System.getProperty("user.dir"), ".env");
        if (!Files.isRegularFile(env)) return;
        Map<String,Object> values = new LinkedHashMap<>();
        try {
            for (String line : Files.readAllLines(env)) {
                String s=line.trim(); if (s.isEmpty() || s.startsWith("#")) continue;
                int split=s.indexOf('='); if (split<=0) continue;
                String key=s.substring(0,split).trim(); String value=s.substring(split+1).trim();
                if ((value.startsWith("\"") && value.endsWith("\"")) || (value.startsWith("'") && value.endsWith("'"))) value=value.substring(1,value.length()-1);
                values.put(key,value);
            }
        } catch (IOException ignored) { return; }
        if (!values.isEmpty()) environment.getPropertySources().addFirst(new MapPropertySource("projectDotEnv", values));
    }
}
