package com.labshare.dto;
import jakarta.validation.constraints.*;
public final class AuthDtos { private AuthDtos() {} public record Register(@NotBlank String username, @Size(min=8) String password, @NotBlank String name, String researchDirection, @Email String email) {} public record Login(@NotBlank String username, @NotBlank String password) {} public record Token(String token, Long userId, String role) {} }
