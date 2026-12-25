cmake_minimum_required(VERSION 3.20)
project(KataCodewars LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

enable_testing()

# Discovery is intentional here: each new standalone kata is a new target.
file(GLOB KATA_SOURCES
    RELATIVE "${CMAKE_CURRENT_SOURCE_DIR}/cpp"
    CONFIGURE_DEPENDS
    "${CMAKE_CURRENT_SOURCE_DIR}/cpp/kyu*/*.cpp"
)

foreach(KATA_SOURCE IN LISTS KATA_SOURCES)
    if(NOT KATA_SOURCE MATCHES "^kyu[1-8]/[a-z][a-z0-9_]*\\.cpp$")
        message(FATAL_ERROR "Invalid kata path: cpp/${KATA_SOURCE}")
    endif()
    string(REGEX REPLACE "\\.cpp$" "" TARGET_NAME "${KATA_SOURCE}")
    string(REPLACE "/" "_" TARGET_NAME "${TARGET_NAME}")

    add_executable("${TARGET_NAME}" "cpp/${KATA_SOURCE}")
    if(MSVC)
        target_compile_options("${TARGET_NAME}" PRIVATE /W4)
    elseif(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
        target_compile_options("${TARGET_NAME}" PRIVATE -Wall -Wextra -Wpedantic)
    endif()

    add_test(NAME "${TARGET_NAME}" COMMAND "${TARGET_NAME}")
    add_custom_target("run_${TARGET_NAME}"
        COMMAND "$<TARGET_FILE:${TARGET_NAME}>"
        DEPENDS "${TARGET_NAME}"
        USES_TERMINAL
        VERBATIM
    )
endforeach()
