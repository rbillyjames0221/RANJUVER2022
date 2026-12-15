cmake_minimum_required(VERSION 3.22.1)
project(RanMobileBootstrap LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# The official SDL3 Android AAR exposes SDL3::SDL3 via Prefab to CMake.
find_package(SDL3 REQUIRED CONFIG)

if(ANDROID)
    add_library(main SHARED src/main.cpp)
    set(RAN_APP_TARGET main)
else()
    add_executable(ranmobile src/main.cpp)
    set(RAN_APP_TARGET ranmobile)
endif()

target_link_libraries(${RAN_APP_TARGET} PRIVATE SDL3::SDL3)
if(ANDROID)
    target_link_libraries(${RAN_APP_TARGET} PRIVATE android log)
endif()

# This project never fabricates vendored bgfx libraries. Build the *same*
# pinned revision of bgfx, bx, bimg for Android arm64 and provide exact paths.
option(RAN_ENABLE_BGFX "Link the native bgfx window-clear bootstrap" OFF)
set(RAN_BGFX_LIB "" CACHE FILEPATH "Android arm64 bgfx static library")
set(RAN_BX_LIB "" CACHE FILEPATH "Matching bx static library")
set(RAN_BIMG_LIB "" CACHE FILEPATH "Matching bimg static library")
set(RAN_BGFX_INCLUDE_DIR "" CACHE PATH "bgfx/include parent")
set(RAN_BX_INCLUDE_DIR "" CACHE PATH "bx/include parent")
set(RAN_BIMG_INCLUDE_DIR "" CACHE PATH "bimg/include parent")

if(RAN_ENABLE_BGFX)
    if(NOT ANDROID)
        message(FATAL_ERROR "bgfx bootstrap is Android-only pending a verified desktop native-window adapter")
    endif()
    foreach(required_path IN ITEMS
            RAN_BGFX_LIB RAN_BX_LIB RAN_BIMG_LIB
            RAN_BGFX_INCLUDE_DIR RAN_BX_INCLUDE_DIR RAN_BIMG_INCLUDE_DIR)
        if(NOT EXISTS "${${required_path}}")
            message(FATAL_ERROR "RAN_ENABLE_BGFX=ON needs a real existing path for ${required_path}")
        endif()
    endforeach()
    add_library(ran_bgfx_vendor STATIC IMPORTED)
    add_library(ran_bimg_vendor STATIC IMPORTED)
    add_library(ran_bx_vendor STATIC IMPORTED)
    set_target_properties(ran_bgfx_vendor PROPERTIES IMPORTED_LOCATION "${RAN_BGFX_LIB}")
    set_target_properties(ran_bimg_vendor PROPERTIES IMPORTED_LOCATION "${RAN_BIMG_LIB}")
    set_target_properties(ran_bx_vendor PROPERTIES IMPORTED_LOCATION "${RAN_BX_LIB}")
    target_include_directories(${RAN_APP_TARGET} PRIVATE
        "${RAN_BGFX_INCLUDE_DIR}" "${RAN_BX_INCLUDE_DIR}" "${RAN_BIMG_INCLUDE_DIR}")
    target_link_libraries(${RAN_APP_TARGET} PRIVATE
        ran_bgfx_vendor ran_bimg_vendor ran_bx_vendor)
    target_compile_definitions(${RAN_APP_TARGET} PRIVATE RAN_ENABLE_BGFX=1)
else()
    target_compile_definitions(${RAN_APP_TARGET} PRIVATE RAN_ENABLE_BGFX=0)
    message(STATUS "RAN_ENABLE_BGFX=OFF: SDL3-only platform bootstrap; NO scene rendering")
endif()
