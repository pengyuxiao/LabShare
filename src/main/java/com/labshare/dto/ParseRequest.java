package com.labshare.dto;
import jakarta.validation.constraints.*;
public record ParseRequest(@NotBlank @Size(max=2000) String text) {}
