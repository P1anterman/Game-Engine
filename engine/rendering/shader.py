from PIL import Image
import numpy as np

from OpenGL.GL import *
from OpenGL.GLU import *

vertex_shader = """
#version 330

layout(location=0) in vec3 position;
layout(location=1) in vec3 color;
layout(location=2) in vec2 uv;
layout(location=3) in float w;

out vec3 fragColor;
out vec2 fragUV;

void main()
{
    gl_Position = vec4(position.xy * w, position.z * w, w);
    fragColor = color;
    fragUV = uv;
}

"""


fragment_shader = """
#version 330

in vec3 fragColor;
in vec2 fragUV;

out vec4 color;

uniform sampler2D s_texture;

void main()
{
    color = texture(s_texture, fragUV);
}
"""

shader = None
texture = None

def create_shader():

    vertex = glCreateShader(GL_VERTEX_SHADER)
    glShaderSource(vertex, vertex_shader)
    glCompileShader(vertex)

    if not glGetShaderiv(vertex, GL_COMPILE_STATUS):
        print(glGetShaderInfoLog(vertex).decode())
        raise RuntimeError("Vertex shader failed")

    fragment = glCreateShader(GL_FRAGMENT_SHADER)
    glShaderSource(fragment, fragment_shader)
    glCompileShader(fragment)

    if not glGetShaderiv(fragment, GL_COMPILE_STATUS):
        print(glGetShaderInfoLog(fragment).decode())
        raise RuntimeError("Fragment shader failed")

    program = glCreateProgram()

    glAttachShader(program, vertex)
    glAttachShader(program, fragment)

    glLinkProgram(program)

    if not glGetProgramiv(program, GL_LINK_STATUS):
        print(glGetProgramInfoLog(program).decode())
        raise RuntimeError("Shader link failed")

    glDeleteShader(vertex)
    glDeleteShader(fragment)

    return program

def initialize_shader():
    global shader
    global texture

    shader = create_shader()
    texture = load_texture(
        "engine/resources/textures/awesomeface.png"
    )

def create_shader():

    vertex = glCreateShader(GL_VERTEX_SHADER)
    glShaderSource(vertex, vertex_shader)
    glCompileShader(vertex)

    if not glGetShaderiv(vertex, GL_COMPILE_STATUS):
        print(glGetShaderInfoLog(vertex).decode())
        raise RuntimeError("Vertex shader failed")

    fragment = glCreateShader(GL_FRAGMENT_SHADER)
    glShaderSource(fragment, fragment_shader)
    glCompileShader(fragment)

    if not glGetShaderiv(fragment, GL_COMPILE_STATUS):
        print(glGetShaderInfoLog(fragment).decode())
        raise RuntimeError("Fragment shader failed")

    program = glCreateProgram()

    glAttachShader(program, vertex)
    glAttachShader(program, fragment)

    glLinkProgram(program)

    if not glGetProgramiv(program, GL_LINK_STATUS):
        print(glGetProgramInfoLog(program).decode())
        raise RuntimeError("Shader link failed")

    glDeleteShader(vertex)
    glDeleteShader(fragment)

    return program


def load_texture(path):
    texture = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture)

    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)

    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)

    image = Image.open(path)
    image = image.transpose(Image.FLIP_TOP_BOTTOM)

    img_data = image.convert("RGBA").tobytes()

    glTexImage2D(
        GL_TEXTURE_2D,
        0,
        GL_RGBA,
        image.width,
        image.height,
        0,
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        img_data
    )

    glGenerateMipmap(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D,0)

    return texture

def renderShader(scene, points):

    
    glUseProgram(shader)

    glActiveTexture(GL_TEXTURE0)
    
    glBindTexture(GL_TEXTURE_2D, texture)

    location = glGetUniformLocation(
        shader,
        "s_texture"
    )
    glUniform1i(location, 0)

    glEnable(GL_DEPTH_TEST)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)