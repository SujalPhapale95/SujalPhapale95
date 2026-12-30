# Builds Sujal Phapale's Collector's Edition Animated Nautical Blueprint Zine (v2).
# 17 XML-verified animated SVGs covering 10 architectural sheets + action stamps + divider.
# Usage: python3 tools/build_zine.py [output_assets_dir]
import base64, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "assets")
os.makedirs(OUT, exist_ok=True)

PAPER   = "#f3ead7"   # Crisp Archival Drafting Paper
PAPER2  = "#e8dbc2"   # Inset Parchment Tone
EDGE    = "#dfd0b2"   # Subtle Aged Paper Margin Tint
INK     = "#16304a"   # Deep Prussian Blue Architectural Ink
BLUE    = "#385a7a"   # Secondary Drafting Blue
BLUE_LT = "#7893ab"   # Fine Dimension & Ruler Ink
RULE    = "#c8bca4"   # Quiet Drafting Grid Rule
RED     = "#c44528"   # Terracotta Fresnel & Stamp Ink
AMBER   = "#efa64f"   # Warm Luminous Optical Glow
TEAL    = "#2f7a6d"   # Sea-Chart / Signal Green Accent

SERIF = "Georgia, 'Times New Roman', serif"
SANS  = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO  = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

ICON_PATHS = {'PyTorch': 'M12 2.2c-.6 0-1.1.2-1.5.7L5.1 8.3a9.2 9.2 0 1 0 13.8 0l-1.6-1.6a1.1 1.1 0 0 0-1.6 1.5l1.6 1.6a6.9 6.9 0 1 1-10.6 0l5.4-5.4a1.1 1.1 0 0 0-.1-2.2zm4.8 3.6a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3z', 'TensorFlow': 'M1.292 5.856L11.54 0v24l-4.095-2.378V7.603l-6.168 3.564.015-5.31zm21.43 5.311l-.014-5.31L12.46 0v24l4.095-2.378V14.87l3.092 1.788-.018-4.618-3.074-1.756V7.603l6.168 3.564z', 'LangChain': 'M9.5 17H7a5 5 0 0 1 0-10h2.5v2.4H7a2.6 2.6 0 1 0 0 5.2h2.5V17zm5 0H17a5 5 0 0 0 0-10h-2.5v2.4H17a2.6 2.6 0 1 1 0 5.2h-2.5V17zM8.5 10.8h7v2.4h-7v-2.4z', 'ChromaDB': 'M12 3a5.5 5.5 0 0 0-5.5 5.5h3A2.5 2.5 0 0 1 12 6a2.5 2.5 0 0 1 2.5 2.5h3A5.5 5.5 0 0 0 12 3zm-7 7.5A5.5 5.5 0 0 0 10.5 16v-3A2.5 2.5 0 0 1 8 10.5H5zm14 0h-3A2.5 2.5 0 0 1 13.5 13v3A5.5 5.5 0 0 0 19 10.5zM6.5 18.5h11V21h-11v-2.5z', 'Hugging Face': 'M12.025 1.13c-5.77 0-10.449 4.647-10.449 10.378 0 1.112.178 2.181.503 3.185.064-.222.203-.444.416-.577a.96.96 0 0 1 .524-.15c.293 0 .584.124.84.284.278.173.48.408.71.694.226.282.458.611.684.951v-.014c.017-.324.106-.622.264-.874s.403-.487.762-.543c.3-.047.596.06.787.203s.31.313.4.467c.15.257.212.468.233.542.01.026.653 1.552 1.657 2.54.616.605 1.01 1.223 1.082 1.912.055.537-.096 1.059-.38 1.572.637.121 1.294.187 1.967.187.657 0 1.298-.063 1.921-.178-.287-.517-.44-1.041-.384-1.581.07-.69.465-1.307 1.081-1.913 1.004-.987 1.647-2.513 1.657-2.539.021-.074.083-.285.233-.542.09-.154.208-.323.4-.467a1.08 1.08 0 0 1 .787-.203c.359.056.604.29.762.543s.247.55.265.874v.015c.225-.34.457-.67.683-.952.23-.286.432-.52.71-.694.257-.16.547-.284.84-.285a.97.97 0 0 1 .524.151c.228.143.373.388.43.625l.006.04a10.3 10.3 0 0 0 .534-3.273c0-5.731-4.678-10.378-10.449-10.378M8.327 6.583a1.5 1.5 0 0 1 .713.174 1.487 1.487 0 0 1 .617 2.013c-.183.343-.762-.214-1.102-.094-.38.134-.532.914-.917.71a1.487 1.487 0 0 1 .69-2.803m7.486 0a1.487 1.487 0 0 1 .689 2.803c-.385.204-.536-.576-.916-.71-.34-.12-.92.437-1.103.094a1.487 1.487 0 0 1 .617-2.013 1.5 1.5 0 0 1 .713-.174m-10.68 1.55a.96.96 0 1 1 0 1.921.96.96 0 0 1 0-1.92m13.838 0a.96.96 0 1 1 0 1.92.96.96 0 0 1 0-1.92M8.489 11.458c.588.01 1.965 1.157 3.572 1.164 1.607-.007 2.984-1.155 3.572-1.164.196-.003.305.12.305.454 0 .886-.424 2.328-1.563 3.202-.22-.756-1.396-1.366-1.63-1.32q-.011.001-.02.006l-.044.026-.01.008-.03.024q-.018.017-.035.036l-.032.04a1 1 0 0 0-.058.09l-.014.025q-.049.088-.11.19a1 1 0 0 1-.083.116 1.2 1.2 0 0 1-.173.18q-.035.029-.075.058a1.3 1.3 0 0 1-.251-.243 1 1 0 0 1-.076-.107c-.124-.193-.177-.363-.337-.444-.034-.016-.104-.008-.2.022q-.094.03-.216.087-.06.028-.125.063l-.13.074q-.067.04-.136.086a3 3 0 0 0-.135.096 3 3 0 0 0-.26.219 2 2 0 0 0-.12.121 2 2 0 0 0-.106.128l-.002.002a2 2 0 0 0-.09.132l-.001.001a1.2 1.2 0 0 0-.105.212q-.013.036-.024.073c-1.139-.875-1.563-2.317-1.563-3.203 0-.334.109-.457.305-.454m.836 10.354c.824-1.19.766-2.082-.365-3.194-1.13-1.112-1.789-2.738-1.789-2.738s-.246-.945-.806-.858-.97 1.499.202 2.362c1.173.864-.233 1.45-.685.64-.45-.812-1.683-2.896-2.322-3.295s-1.089-.175-.938.647 2.822 2.813 2.562 3.244-1.176-.506-1.176-.506-2.866-2.567-3.49-1.898.473 1.23 2.037 2.16c1.564.932 1.686 1.178 1.464 1.53s-3.675-2.511-4-1.297c-.323 1.214 3.524 1.567 3.287 2.405-.238.839-2.71-1.587-3.216-.642-.506.946 3.49 2.056 3.522 2.064 1.29.33 4.568 1.028 5.713-.624m5.349 0c-.824-1.19-.766-2.082.365-3.194 1.13-1.112 1.789-2.738 1.789-2.738s.246-.945.806-.858.97 1.499-.202 2.362c-1.173.864.233 1.45.685.64.451-.812 1.683-2.896 2.322-3.295s1.089-.175.938.647-2.822 2.813-2.562 3.244 1.176-.506 1.176-.506 2.866-2.567 3.49-1.898-.473 1.23-2.037 2.16c-1.564.932-1.686 1.178-1.464 1.53s3.675-2.511 4-1.297c.323 1.214-3.524 1.567-3.287 2.405.238.839 2.71-1.587 3.216-.642.506.946-3.49 2.056-3.522 2.064-1.29.33-4.568 1.028-5.713-.624', 'Python': 'M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088', 'FastAPI': 'M12 .0387C5.3729.0384.0003 5.3931 0 11.9988c-.001 6.6066 5.372 11.9628 12 11.9625 6.628.0003 12.001-5.3559 12-11.9625-.0003-6.6057-5.3729-11.9604-12-11.96m-.829 5.4153h7.55l-7.5805 5.3284h5.1828L5.279 18.5436q2.9466-6.5444 5.892-13.0896', 'SQL': 'M12 2C7.03 2 3 3.57 3 5.5S7.03 9 12 9s9-1.57 9-3.5S16.97 2 12 2zm-9 6.2v3.3C3 13.43 7.03 15 12 15s9-1.57 9-3.5V8.2C19.1 9.8 15.8 10.7 12 10.7S4.9 9.8 3 8.2zm0 6v3.3C3 19.43 7.03 21 12 21s9-1.57 9-3.5v-3.3c-1.9 1.6-5.2 2.5-9 2.5s-7.1-.9-9-2.5z', 'NumPy': 'M12 2L3.5 6.8v10.4L12 22l8.5-4.8V6.8L12 2zm0 2.3l6 3.4-6 3.4-6-3.4 6-3.4zM5.5 9.4l5.5 3.1v6.9l-5.5-3.1V9.4zm13 0v6.9L13 19.4v-6.9l5.5-3.1z', 'pytest': 'M2.6152 0v.8867h3.8399V0zm5.0215 0v.8867h3.8418V0zm4.957 0v.8867h3.8418V0zm4.9356 0v.8867h3.8418V0zM2.4473 1.8945a.935.935 0 0 0-.9356.9356c0 .517.4185.9375.9356.9375h19.1054c.5171 0 .9356-.4204.9356-.9375a.935.935 0 0 0-.9356-.9356zm.168 2.8477V24H6.455V4.7422zm5.0214 0V20.543h3.8418V4.7422zm4.957 0V15.291h3.8497V4.7422zm4.9356 0v6.4941h3.8418V4.7422z', 'Next.js': 'M18.665 21.978C16.758 23.255 14.465 24 12 24 5.377 24 0 18.623 0 12S5.377 0 12 0s12 5.377 12 12c0 3.583-1.574 6.801-4.067 9.001L9.219 7.2H7.2v9.596h1.615V9.251l9.85 12.727Zm-3.332-8.533 1.6 2.061V7.2h-1.6v6.245Z', 'React': 'M14.23 12.004a2.236 2.236 0 0 1-2.235 2.236 2.236 2.236 0 0 1-2.236-2.236 2.236 2.236 0 0 1 2.235-2.236 2.236 2.236 0 0 1 2.236 2.236zm2.648-10.69c-1.346 0-3.107.96-4.888 2.622-1.78-1.653-3.542-2.602-4.887-2.602-.41 0-.783.093-1.106.278-1.375.793-1.683 3.264-.973 6.365C1.98 8.917 0 10.42 0 12.004c0 1.59 1.99 3.097 5.043 4.03-.704 3.113-.39 5.588.988 6.38.32.187.69.275 1.102.275 1.345 0 3.107-.96 4.888-2.624 1.78 1.654 3.542 2.603 4.887 2.603.41 0 .783-.09 1.106-.275 1.374-.792 1.683-3.263.973-6.365C22.02 15.096 24 13.59 24 12.004c0-1.59-1.99-3.097-5.043-4.032.704-3.11.39-5.587-.988-6.38-.318-.184-.688-.277-1.092-.278zm-.005 1.09v.006c.225 0 .406.044.558.127.666.382.955 1.835.73 3.704-.054.46-.142.945-.25 1.44-.96-.236-2.006-.417-3.107-.534-.66-.905-1.345-1.727-2.035-2.447 1.592-1.48 3.087-2.292 4.105-2.295zm-9.77.02c1.012 0 2.514.808 4.11 2.28-.686.72-1.37 1.537-2.02 2.442-1.107.117-2.154.298-3.113.538-.112-.49-.195-.964-.254-1.42-.23-1.868.054-3.32.714-3.707.19-.09.4-.127.563-.132zm4.882 3.05c.455.468.91.992 1.36 1.564-.44-.02-.89-.034-1.345-.034-.46 0-.915.01-1.36.034.44-.572.895-1.096 1.345-1.565zM12 8.1c.74 0 1.477.034 2.202.093.406.582.802 1.203 1.183 1.86.372.64.71 1.29 1.018 1.946-.308.655-.646 1.31-1.013 1.95-.38.66-.773 1.288-1.18 1.87-.728.063-1.466.098-2.21.098-.74 0-1.477-.035-2.202-.093-.406-.582-.802-1.204-1.183-1.86-.372-.64-.71-1.29-1.018-1.946.303-.657.646-1.313 1.013-1.954.38-.66.773-1.286 1.18-1.868.728-.064 1.466-.098 2.21-.098zm-3.635.254c-.24.377-.48.763-.704 1.16-.225.39-.435.782-.635 1.174-.265-.656-.49-1.31-.676-1.947.64-.15 1.315-.283 2.015-.386zm7.26 0c.695.103 1.365.23 2.006.387-.18.632-.405 1.282-.66 1.933-.2-.39-.41-.783-.64-1.174-.225-.392-.465-.774-.705-1.146zm3.063.675c.484.15.944.317 1.375.498 1.732.74 2.852 1.708 2.852 2.476-.005.768-1.125 1.74-2.857 2.475-.42.18-.88.342-1.355.493-.28-.958-.646-1.956-1.1-2.98.45-1.017.81-2.01 1.085-2.964zm-13.395.004c.278.96.645 1.957 1.1 2.98-.45 1.017-.812 2.01-1.086 2.964-.484-.15-.944-.318-1.37-.5-1.732-.737-2.852-1.706-2.852-2.474 0-.768 1.12-1.742 2.852-2.476.42-.18.88-.342 1.356-.494zm11.678 4.28c.265.657.49 1.312.676 1.948-.64.157-1.316.29-2.016.39.24-.375.48-.762.705-1.158.225-.39.435-.788.636-1.18zm-9.945.02c.2.392.41.783.64 1.175.23.39.465.772.705 1.143-.695-.102-1.365-.23-2.006-.386.18-.63.406-1.282.66-1.933zM17.92 16.32c.112.493.2.968.254 1.423.23 1.868-.054 3.32-.714 3.708-.147.09-.338.128-.563.128-1.012 0-2.514-.807-4.11-2.28.686-.72 1.37-1.536 2.02-2.44 1.107-.118 2.154-.3 3.113-.54zm-11.83.01c.96.234 2.006.415 3.107.532.66.905 1.345 1.727 2.035 2.446-1.595 1.483-3.092 2.295-4.11 2.295-.22-.005-.406-.05-.553-.132-.666-.38-.955-1.834-.73-3.703.054-.46.142-.944.25-1.438zm4.56.64c.44.02.89.034 1.345.034.46 0 .915-.01 1.36-.034-.44.572-.895 1.095-1.345 1.565-.455-.47-.91-.993-1.36-1.565z', 'TypeScript': 'M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z', 'JavaScript': 'M2 2h20v20H2V2zm10.2 15.2c0 1.4-.9 2.2-2.4 2.2-1.2 0-2-.5-2.5-1.3l1.4-.9c.3.5.6.8 1.1.8.5 0 .8-.2.8-1v-5.6h1.6v5.8zm4.8 2.2c-1.5 0-2.5-.6-3.1-1.6l1.4-.8c.4.6.9 1 1.7 1 .7 0 1.1-.3 1.1-.8 0-.6-.4-.8-1.4-1.2l-.5-.2c-1.4-.6-2.2-1.3-2.2-2.7 0-1.3 1-2.3 2.6-2.3 1.2 0 2 .4 2.6 1.4l-1.3.8c-.3-.5-.7-.7-1.3-.7-.6 0-.9.3-.9.7 0 .5.3.7 1.2 1.1l.5.2c1.6.7 2.4 1.4 2.4 2.8 0 1.6-1.2 2.3-2.8 2.3z', 'Git': 'M13.09 23.549a1.54 1.54 0 0 1-2.18 0L.451 13.089a1.54 1.54 0 0 1 0-2.179l7.191-7.19 2.733 2.733a1.85 1.85 0 0 0 .964 2.326v6.66a1.849 1.849 0 1 0 1.54 0V8.957l2.508 2.508a1.85 1.85 0 1 0 1.09-1.09l-2.634-2.634a1.85 1.85 0 0 0-2.378-2.377L8.73 2.63 10.91.451a1.54 1.54 0 0 1 2.179 0l10.459 10.46a1.54 1.54 0 0 1 0 2.179z', 'Blender': 'M12.6 3.2a1.2 1.2 0 0 0-.8 2.1l2.7 2.1H6.2a1.2 1.2 0 0 0 0 2.4h4.4l-6.8 5.2a1.3 1.3 0 0 0 1.5 2l3.7-2.8a6.8 6.8 0 1 0 12.8-1.1 6.8 6.8 0 0 0-3-4.6L13.5 3.4a1.2 1.2 0 0 0-.9-.2zm2.6 7.5a3.7 3.7 0 1 1 0 7.4 3.7 3.7 0 0 1 0-7.4zm0 2a1.7 1.7 0 1 0 0 3.4 1.7 1.7 0 0 0 0-3.4z', 'Three.js': 'M4 3l17 5.2L8.2 21 4 3zm2.6 3.1l2.7 11.4 8.2-8.2-10.9-3.2zm3.2 2.9l4.8 1.5-3.6 3.6-1.2-5.1z', 'Docker': 'M20.5 5A2.5 2.5 0 0 0 18 7.5 2.5 2.5 0 0 0 15.5 5H12v2a3 3 0 0 0 3 3h1.5v1.5H15A4.5 4.5 0 0 1 10.5 7V5H4a4 4 0 0 0-4 4v6a4 4 0 0 0 4 4h11a4 4 0 0 0 4-4v-5h2a3 3 0 0 0 3-3V5Z', 'AWS': 'M7.5 15h9.2a3.8 3.8 0 0 0 .8-7.5A5.3 5.3 0 0 0 7.4 6.4 4.2 4.2 0 0 0 7.5 15zm-3 3.4c3.8 2.6 9.9 2.9 14.5.7l-.7-1.3c-4 1.8-9.3 1.6-12.9-.7l-.9 1.3zm14.9 1.7l1.8-2.6-3.1-.4 1.3 3z', 'Cisco': 'M1.5 12h1.6v4H1.5v-4zm2.6-3h1.6v7H4.1V9zm2.6-3h1.6v10H6.7V6zm2.6 3h1.6v7H9.3V9zm2.6 3h1.6v4h-1.6v-4zm2.6-3h1.6v7h-1.6V9zm2.6-3h1.6v10h-1.6V6zm2.6 3h1.6v7h-1.6V9zm2.6 3h1.6v4h-1.6v-4z', 'PostgreSQL': 'M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z', 'Pandas': 'M5 3h3v7H5V3zm0 9h3v3H5v-3zm0 5h3v4H5v-4zm5.5-11h3v4h-3V6zm0 6h3v9h-3v-9zM16 3h3v4h-3V3zm0 6h3v3h-3V9zm0 5h3v7h-3v-7z'}


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def svg(w, h, body, label, style="", defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}">\n<title>{esc(label)}</title>\n'
        f'<defs>\n<style>.f{{font-family:{SERIF};}}.s{{font-family:{SANS};}}.m{{font-family:{MONO};}}{style}</style>\n{defs}\n</defs>\n'
        f'{body}\n</svg>\n'
    )


def txt(x, y, t, size=14, fill=INK, anchor="start", cls="m", weight="700", extra=""):
    return (
        f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(t)}</text>'
    )


def paper_defs(uid="s"):
    return f'''
  <radialGradient id="pg_{uid}" cx="50%" cy="46%" r="68%">
    <stop offset="0%" stop-color="{PAPER}"/>
    <stop offset="76%" stop-color="{PAPER}"/>
    <stop offset="100%" stop-color="{EDGE}"/>
  </radialGradient>
  <pattern id="dgrid_{uid}" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{RULE}" stroke-width="0.52" opacity="0.55"/>
  </pattern>
  <pattern id="dmaj_{uid}" width="120" height="120" patternUnits="userSpaceOnUse">
    <rect width="120" height="120" fill="url(#dgrid_{uid})"/>
    <path d="M 120 0 L 0 0 0 120" fill="none" stroke="{RULE}" stroke-width="0.85" opacity="0.72"/>
  </pattern>
  <pattern id="hatch_{uid}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <line x1="0" y1="0" x2="0" y2="7" stroke="{INK}" stroke-width="0.85" opacity="0.42"/>
  </pattern>
  <pattern id="redHatch_{uid}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
    <line x1="0" y1="0" x2="0" y2="6" stroke="{RED}" stroke-width="0.85" opacity="0.36"/>
  </pattern>
  <pattern id="tealHatch_{uid}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <line x1="0" y1="0" x2="0" y2="6" stroke="{TEAL}" stroke-width="0.85" opacity="0.35"/>
  </pattern>
'''


def drafting_sheet(w, h, sheet_no, sheet_title, scale_note="SCALE 1:1", uid="s"):
    zone_marks = []
    letters = ["A", "B", "C", "D", "E", "F"]
    step = (w - 32) / 6.0
    for i in range(6):
        zx = 16 + i * step
        mid = zx + step / 2.0
        if i > 0:
            zone_marks.append(
                f'<line x1="{zx:.1f}" y1="8" x2="{zx:.1f}" y2="16" stroke="{INK}" stroke-width="0.8" opacity="0.58"/>'
                f'<line x1="{zx:.1f}" y1="{h-16}" x2="{zx:.1f}" y2="{h-8}" stroke="{INK}" stroke-width="0.8" opacity="0.58"/>'
            )
        zone_marks.append(f'<text x="{mid:.1f}" y="{h-9.5}" class="m" font-size="6.5" fill="{BLUE_LT}" text-anchor="middle">{letters[i]}</text>')
    side_ticks = "".join(
        f'<line x1="8" y1="{y}" x2="14" y2="{y}" stroke="{BLUE_LT}" stroke-width="0.6"/>'
        f'<line x1="{w-14}" y1="{y}" x2="{w-8}" y2="{y}" stroke="{BLUE_LT}" stroke-width="0.6"/>'
        for y in range(64, h - 22, 36)
    )
    body = f'''
<rect width="{w}" height="{h}" rx="3" fill="url(#pg_{uid})"/>
<rect x="16" y="16" width="{w-32}" height="{h-32}" fill="url(#dmaj_{uid})"/>
<rect x="8" y="8" width="{w-16}" height="{h-16}" fill="none" stroke="{INK}" stroke-width="1.6"/>
<rect x="16" y="16" width="{w-32}" height="{h-32}" fill="none" stroke="{INK}" stroke-width="0.8"/>
{"".join(zone_marks)}
{side_ticks}
<!-- Corner optical crop crosshairs -->
<circle cx="12" cy="12" r="1.4" fill="{RED}"/><circle cx="{w-12}" cy="12" r="1.4" fill="{RED}"/>
<circle cx="12" cy="{h-12}" r="1.4" fill="{RED}"/><circle cx="{w-12}" cy="{h-12}" r="1.4" fill="{RED}"/>
<!-- Top Folio Header Band -->
<line x1="16" y1="42" x2="{w-16}" y2="42" stroke="{INK}" stroke-width="1"/>
<rect x="16" y="16" width="112" height="26" fill="{INK}"/>
{txt(72, 33, sheet_no, 10.5, PAPER, "middle", "m", "700", 'letter-spacing="1.4"')}
{txt(142, 33, sheet_title, 11.5, INK, "start", "m", "700", 'letter-spacing="1.35"')}
{txt(w-28, 33, scale_note, 9.8, BLUE, "end", "m", "600", 'letter-spacing="1"')}
'''
    return paper_defs(uid), body


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


# ==============================================================================
# 0. HERO SVG — Upgraded Volumetric Fresnel Cones + Drifting Light Motes + Engraved Scale Bar
# ==============================================================================
def build_hero_animated():
    hero_jpg = os.path.join(OUT, "hero-base.jpg")
    with open(hero_jpg, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")

    lx, ly = 696.9, 96.2
    ax, ay = 368.5, 115.5
    cx, cy = 135.0, 342.0

    astro_ticks = []
    for deg in range(0, 360, 15):
        rad = math.radians(deg)
        r1 = 44 if deg % 45 == 0 else 47
        r2 = 52
        astro_ticks.append(
            f'<line x1="{ax + r1*math.cos(rad):.1f}" y1="{ay + r1*math.sin(rad):.1f}" '
            f'x2="{ax + r2*math.cos(rad):.1f}" y2="{ay + r2*math.sin(rad):.1f}" '
            f'stroke="{INK}" stroke-width="{1.15 if deg%45==0 else 0.7}" opacity="0.44"/>'
        )

    # Gentle warm luminous dust motes drifting outward inside the left & right Fresnel cones
    motes = []
    mote_specs = [
        (672, 92, -185, -26, 1.9, 5.8, 0.0),
        (670, 99, -205, 18,  1.6, 6.6, 1.3),
        (676, 88, -160, -14, 1.5, 5.2, 2.6),
        (668, 102,-195, 24,  1.8, 6.2, 3.8),
        (722, 92,  180, -24, 1.9, 6.0, 0.7),
        (724, 100, 198, 19,  1.6, 6.8, 2.0),
        (718, 89,  155, -13, 1.5, 5.4, 3.3),
        (726, 103, 188, 22,  1.8, 6.4, 4.5),
    ]
    for mx, my, dx, dy, rm, dur, dly in mote_specs:
        motes.append(
            f'<circle cx="{mx}" cy="{my}" r="{rm}" fill="#fff3cf" opacity="0">'
            f'<animateTransform attributeName="transform" type="translate" values="0,0;{dx},{dy}" dur="{dur}s" begin="{dly}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;0.82;0.55;0" keyTimes="0;0.2;0.75;1" dur="{dur}s" begin="{dly}s" repeatCount="indefinite"/>'
            f'</circle>'
        )

    defs = f'''
  <clipPath id="hc"><rect width="1000" height="429" rx="3"/></clipPath>
  <clipPath id="wedgeL"><polygon points="{lx},{ly} 446,12 446,180"/></clipPath>
  <clipPath id="wedgeR"><polygon points="{lx},{ly} 948,12 948,180"/></clipPath>
  <filter id="beamBlur" x="-20%" y="-35%" width="140%" height="170%"><feGaussianBlur stdDeviation="5.5"/></filter>
  <filter id="coreBlur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>
  <linearGradient id="beamGradL" x1="1" y1="0.5" x2="0" y2="0.5">
    <stop offset="0%"   stop-color="{AMBER}" stop-opacity="0.64"/>
    <stop offset="28%"  stop-color="{RED}"   stop-opacity="0.30"/>
    <stop offset="72%"  stop-color="{RED}"   stop-opacity="0.09"/>
    <stop offset="100%" stop-color="{RED}"   stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="beamGradR" x1="0" y1="0.5" x2="1" y2="0.5">
    <stop offset="0%"   stop-color="{AMBER}" stop-opacity="0.64"/>
    <stop offset="28%"  stop-color="{RED}"   stop-opacity="0.30"/>
    <stop offset="72%"  stop-color="{RED}"   stop-opacity="0.09"/>
    <stop offset="100%" stop-color="{RED}"   stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="sheenGradL" x1="1" y1="0.5" x2="0" y2="0.5">
    <stop offset="0%"   stop-color="#fff4d6" stop-opacity="0.68"/>
    <stop offset="45%"  stop-color="{AMBER}" stop-opacity="0.26"/>
    <stop offset="100%" stop-color="{AMBER}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="sheenGradR" x1="0" y1="0.5" x2="1" y2="0.5">
    <stop offset="0%"   stop-color="#fff4d6" stop-opacity="0.68"/>
    <stop offset="45%"  stop-color="{AMBER}" stop-opacity="0.26"/>
    <stop offset="100%" stop-color="{AMBER}" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="fresnelGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%"   stop-color="#fff7de" stop-opacity="0.96"/>
    <stop offset="38%"  stop-color="{AMBER}" stop-opacity="0.60"/>
    <stop offset="72%"  stop-color="{RED}"   stop-opacity="0.22"/>
    <stop offset="100%" stop-color="{RED}"   stop-opacity="0"/>
  </radialGradient>
'''
    style = (
        ".spinSlow{animation:sp 48s linear infinite;transform-origin:368.5px 115.5px}"
        ".spinRev{animation:spr 36s linear infinite;transform-origin:135px 342px}"
        ".spinLens{animation:sp 30s linear infinite;transform-origin:696.9px 96.2px}"
        "@keyframes sp{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
        "@keyframes spr{from{transform:rotate(360deg)}to{transform:rotate(0deg)}}"
        ".coneL{animation:cL 7.6s ease-in-out infinite;transform-origin:696.9px 96.2px}"
        ".coneR{animation:cR 7.6s ease-in-out infinite;transform-origin:696.9px 96.2px}"
        "@keyframes cL{0%,100%{opacity:.80;transform:rotate(-1.2deg)}50%{opacity:.22;transform:rotate(1.4deg)}}"
        "@keyframes cR{0%,100%{opacity:.22;transform:rotate(1.2deg)}50%{opacity:.80;transform:rotate(-1.4deg)}}"
        ".sheenL{animation:shL 7.6s ease-in-out infinite;transform-origin:696.9px 96.2px}"
        ".sheenR{animation:shR 7.6s ease-in-out infinite;transform-origin:696.9px 96.2px}"
        "@keyframes shL{0%,100%{transform:rotate(-5.5deg);opacity:.64}50%{transform:rotate(5.5deg);opacity:.18}}"
        "@keyframes shR{0%,100%{transform:rotate(5.5deg);opacity:.18}50%{transform:rotate(-5.5deg);opacity:.64}}"
        ".core{animation:cr 3.8s ease-in-out infinite}@keyframes cr{0%,100%{opacity:.90}50%{opacity:.34}}"
        ".rip1{animation:rp 5.4s cubic-bezier(.22,.68,.36,1) infinite;transform-origin:696.9px 96.2px}"
        ".rip2{animation:rp 5.4s 2.7s cubic-bezier(.22,.68,.36,1) infinite;transform-origin:696.9px 96.2px}"
        "@keyframes rp{0%{transform:scale(.32);opacity:.48}100%{transform:scale(2.3);opacity:0}}"
        ".wave{animation:wv 6.8s ease-in-out infinite}@keyframes wv{0%,100%{transform:translateX(-10px);opacity:.42}50%{transform:translateX(14px);opacity:.14}}"
    )

    body = f'''
<g clip-path="url(#hc)">
  <image href="data:image/jpeg;base64,{b64}" x="0" y="0" width="1000" height="429" preserveAspectRatio="xMidYMid slice"/>

  <!-- Volumetric Counter-Sweeping Fresnel Light Cones -->
  <g clip-path="url(#wedgeL)" filter="url(#beamBlur)">
    <polygon points="{lx-10},{ly-10} 452,24 452,168 {lx-10},{ly+10}" fill="url(#beamGradL)" class="coneL"/>
    <polygon points="{lx-10},{ly-5} 464,66 464,126 {lx-10},{ly+5}" fill="url(#sheenGradL)" class="sheenL"/>
  </g>
  <g clip-path="url(#wedgeR)" filter="url(#beamBlur)">
    <polygon points="{lx+10},{ly-10} 944,24 944,168 {lx+10},{ly+10}" fill="url(#beamGradR)" class="coneR"/>
    <polygon points="{lx+10},{ly-5} 932,66 932,126 {lx+10},{ly+5}" fill="url(#sheenGradR)" class="sheenR"/>
  </g>

  <!-- Luminous Dust Motes Drifting inside the Beam -->
  <g>{"".join(motes)}</g>

  <circle cx="{lx}" cy="{ly}" r="34" fill="none" stroke="{RED}" stroke-width="0.95" class="rip1"/>
  <circle cx="{lx}" cy="{ly}" r="34" fill="none" stroke="{RED}" stroke-width="0.8" class="rip2"/>
  <circle cx="{lx}" cy="{ly}" r="28" fill="url(#fresnelGlow)" filter="url(#coreBlur)" class="core"/>

  <g class="spinLens">
    <circle cx="{lx}" cy="{ly}" r="88" fill="none" stroke="{INK}" stroke-width="0.85" stroke-dasharray="14 8 3 8" opacity="0.42"/>
    <circle cx="{lx+88}" cy="{ly}" r="2.4" fill="{RED}" opacity="0.72"/>
    <circle cx="{lx-88}" cy="{ly}" r="2.4" fill="{RED}" opacity="0.72"/>
  </g>

  <g class="spinSlow">
    <circle cx="{ax}" cy="{ay}" r="54" fill="none" stroke="{INK}" stroke-width="0.85" stroke-dasharray="10 6" opacity="0.42"/>
    {"".join(astro_ticks)}
    <circle cx="{ax+54}" cy="{ay}" r="2.4" fill="{RED}" opacity="0.72"/>
  </g>

  <g class="spinRev">
    <circle cx="{cx}" cy="{cy}" r="56" fill="none" stroke="{INK}" stroke-width="0.9" stroke-dasharray="12 6 2 6" opacity="0.46"/>
    <circle cx="{cx}" cy="{cy-56}" r="2.6" fill="{RED}" opacity="0.7"/>
    <circle cx="{cx}" cy="{cy+56}" r="2.1" fill="{INK}" opacity="0.52"/>
  </g>

  <g class="wave">
    <path d="M 38 228 Q 78 223 118 228 T 198 228" fill="none" stroke="{INK}" stroke-width="1" opacity="0.52"/>
    <path d="M 244 268 Q 290 263 336 268 T 426 268" fill="none" stroke="{BLUE}" stroke-width="1" opacity="0.48"/>
    <path d="M 304 342 Q 352 337 400 342 T 488 342" fill="none" stroke="{INK}" stroke-width="1" opacity="0.42"/>
  </g>

  <!-- Engraved Archival Folio Captions & Graphic Scale Bar -->
  <rect x="20" y="18" width="144" height="20" fill="{PAPER}" fill-opacity="0.88" stroke="{INK}" stroke-width="0.85"/>
  {txt(92, 31.5, "FIG. 00 // LIGHTHOUSE", 8.3, INK, "middle", "m", "700", 'letter-spacing="1.1"')}

  <rect x="814" y="18" width="166" height="20" fill="{PAPER}" fill-opacity="0.88" stroke="{INK}" stroke-width="0.85"/>
  {txt(897, 31.5, "1ST ORDER FRESNEL · 1:50", 8, RED, "middle", "m", "700", 'letter-spacing="0.9"')}

  <!-- Graphic Nautical Scale Bar (Bottom-Right Corner) -->
  <g transform="translate(838 392)">
    <rect x="0" y="0" width="142" height="20" fill="{PAPER}" fill-opacity="0.88" stroke="{INK}" stroke-width="0.75"/>
    <rect x="10" y="11" width="30" height="4" fill="{INK}"/>
    <rect x="40" y="11" width="30" height="4" fill="none" stroke="{INK}" stroke-width="0.8"/>
    <rect x="70" y="11" width="30" height="4" fill="{RED}"/>
    <rect x="100" y="11" width="30" height="4" fill="none" stroke="{INK}" stroke-width="0.8"/>
    {txt(10, 9, "0", 6.5, INK)}{txt(40, 9, "5", 6.5, INK)}{txt(70, 9, "10", 6.5, INK)}{txt(100, 9, "15", 6.5, INK)}{txt(132, 9, "20m", 6.5, RED, "end")}
  </g>

  <rect x="8" y="8" width="984" height="413" fill="none" stroke="{INK}" stroke-width="1.6" opacity="0.88"/>
</g>
'''
    write("hero.svg", svg(1000, 429, body, "Animated vintage architectural blueprint cross-section of a coastal lighthouse with volumetric Fresnel beams, floating motes, and rotating drafting dials", style, defs))


# ==============================================================================
# 1. UPGRADED TITLE BLOCK — Circular Lighthouse Monogram + Revision Log + Rubber Stamp
# ==============================================================================
def build_title_block():
    W, H = 1000, 154
    defs = paper_defs("tb")
    style = (
        ".pulse{animation:pl 2.4s ease-in-out infinite}@keyframes pl{0%,100%{opacity:1}50%{opacity:.25}}"
        ".stamp{animation:st .8s cubic-bezier(.22,1,.36,1) .2s both;transform-origin:564px 58px}"
        "@keyframes st{from{opacity:0;transform:translate(564px,58px) scale(1.22) rotate(-13deg)}to{opacity:1;transform:translate(564px,58px) scale(1) rotate(-9deg)}}"
        ".sweep{animation:sw 8s ease-in-out infinite}@keyframes sw{0%,100%{transform:translateX(0)}50%{transform:translateX(560px)}}"
        ".mring{animation:sp 44s linear infinite;transform-origin:66px 77px}@keyframes sp{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
    )
    body = f'''
<rect width="{W}" height="{H}" rx="3" fill="url(#pg_tb)"/>
<rect x="14" y="14" width="{W-28}" height="{H-28}" fill="url(#dgrid_tb)"/>
<rect x="8" y="8" width="{W-16}" height="{H-16}" fill="none" stroke="{INK}" stroke-width="1.8"/>
<rect x="14" y="14" width="{W-28}" height="{H-28}" fill="none" stroke="{INK}" stroke-width="0.75"/>
<circle cx="11" cy="11" r="1.3" fill="{RED}"/><circle cx="{W-11}" cy="11" r="1.3" fill="{RED}"/>
<circle cx="11" cy="{H-11}" r="1.3" fill="{RED}"/><circle cx="{W-11}" cy="{H-11}" r="1.3" fill="{RED}"/>
<rect x="28" y="12" width="36" height="3.5" fill="{RED}" class="sweep" opacity="0.82"/>

<!-- Left Circular Engraved Lighthouse Monogram Seal -->
<g>
  <circle cx="66" cy="77" r="38" fill="{PAPER2}" stroke="{INK}" stroke-width="1.5"/>
  <circle cx="66" cy="77" r="33" fill="none" stroke="{BLUE_LT}" stroke-width="0.85" stroke-dasharray="4 3" class="mring"/>
  <!-- Mini lighthouse silhouette inside monogram -->
  <line x1="42" y1="61" x2="58" y2="63" stroke="{RED}" stroke-width="1"/>
  <line x1="40" y1="65" x2="58" y2="65" stroke="{RED}" stroke-width="1.2"/>
  <line x1="74" y1="63" x2="90" y2="61" stroke="{RED}" stroke-width="1"/>
  <line x1="74" y1="65" x2="92" y2="65" stroke="{RED}" stroke-width="1.2"/>
  <polygon points="59,72 73,72 77,100 55,100" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>
  <rect x="61" y="60" width="10" height="12" fill="none" stroke="{INK}" stroke-width="1.2"/>
  <circle cx="66" cy="66" r="3" fill="{RED}"/>
  <path d="M 59 60 Q 66 52 73 60 Z" fill="{INK}"/>
  <line x1="47" y1="100" x2="85" y2="100" stroke="{INK}" stroke-width="1.4"/>
  {txt(66, 93, "SP", 8.5, INK, "middle", "f", "700")}
</g>

<!-- Center Architect Identity -->
{txt(122, 43, "FOLIO NO. 26  ·  NAVI MUMBAI, INDIA  ·  SOFTWARE & 3D", 10, RED, "start", "m", "700", 'letter-spacing="1.4"')}
{txt(122, 91, "Sujal Phapale", 44, INK, "start", "f", "700", 'letter-spacing="0.5"')}
{txt(122, 118, "AI / ML Engineer  ·  FastAPI Backend Developer  ·  Blender 3D Artist", 12.8, BLUE, "start", "m", "600")}

<!-- Right Architectural Specification & Revision Table -->
<line x1="646" y1="14" x2="646" y2="140" stroke="{INK}" stroke-width="1"/>
<line x1="646" y1="56" x2="986" y2="56" stroke="{INK}" stroke-width="0.8"/>
<line x1="646" y1="98" x2="986" y2="98" stroke="{INK}" stroke-width="0.8"/>
<line x1="816" y1="56" x2="816" y2="140" stroke="{INK}" stroke-width="0.8"/>

{txt(660, 31, "EDUCATION", 8.5, BLUE_LT)}
{txt(660, 47, "B.Tech Computer Eng · RAIT '26", 11, INK, "start", "s", "700")}
{txt(974, 47, "REV 02", 8.5, RED, "end", "m", "800")}

{txt(660, 72, "CORE FOCUS", 8.5, BLUE_LT)}
{txt(660, 88, "AI / ML · RAG · APIs", 11, INK, "start", "m", "700")}

{txt(828, 72, "3D & MOTION", 8.5, BLUE_LT)}
{txt(828, 88, "Blender · Three.js", 11, INK, "start", "m", "700")}

{txt(660, 114, "GITHUB", 8.5, BLUE_LT)}
{txt(660, 130, "@SujalPhapale95", 11, INK, "start", "m", "700")}

{txt(828, 114, "STATUS", 8.5, BLUE_LT)}
<circle cx="833" cy="126.5" r="3.5" fill="{RED}" class="pulse"/>
{txt(843, 130, "OPEN TO SWE / AI", 10.5, RED, "start", "m", "800")}

<!-- Terracotta Approval Stamp -->
<g class="stamp">
  <rect x="-54" y="-17" width="108" height="34" rx="2" fill="none" stroke="{RED}" stroke-width="2"/>
  <rect x="-50" y="-13" width="100" height="26" rx="1" fill="none" stroke="{RED}" stroke-width="0.8"/>
  {txt(0, -1, "APPROVED", 10, RED, "middle", "m", "800", 'letter-spacing="1.8"')}
  {txt(0, 10, "READY TO SHIP", 7.5, RED, "middle", "m", "700", 'letter-spacing="0.8"')}
</g>
'''
    write("title-block.svg", svg(W, H, body, "Architectural Title Block for Sujal Phapale", style, defs))


# ==============================================================================
# 2. ACTION STAMPS & ENGRAVED NAUTICAL DIVIDER
# ==============================================================================
def build_action_stamp(name, code, title, sub, accent):
    W, H = 236, 62
    style = (
        ".arr{animation:ar 2.6s ease-in-out infinite}@keyframes ar{0%,100%{transform:translateX(0)}50%{transform:translateX(4px)}}"
        ".dot{animation:dt 3s ease-in-out infinite}@keyframes dt{0%,100%{opacity:1}50%{opacity:.25}}"
    )
    body = f'''
<rect width="{W}" height="{H}" rx="2" fill="{PAPER}"/>
<rect x="3" y="3" width="{W-6}" height="{H-6}" fill="none" stroke="{INK}" stroke-width="1.4"/>
<rect x="6" y="6" width="{W-12}" height="{H-12}" fill="none" stroke="{RULE}" stroke-width="0.7"/>
<rect x="3" y="3" width="6" height="{H-6}" fill="{accent}"/>
<circle cx="22" cy="20" r="2.8" fill="{accent}" class="dot"/>
{txt(32, 23, code, 8.5, accent, "start", "m", "800", 'letter-spacing="1.3"')}
{txt(20, 41, title, 14.5, INK, "start", "f", "700")}
{txt(20, 53, sub, 9.5, BLUE, "start", "m", "600")}
<g class="arr">{txt(W-18, 36, "→", 15, accent, "end", "m", "700")}</g>
'''
    write(name, svg(W, H, body, f"{title} — {sub}", style))


def build_divider():
    W, H = 1000, 28
    style = ".spin{animation:sp 24s linear infinite;transform-origin:500px 14px}@keyframes sp{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
    body = f'''
<line x1="20" y1="14" x2="464" y2="14" stroke="{BLUE_LT}" stroke-width="0.9" stroke-dasharray="6 4"/>
<line x1="536" y1="14" x2="980" y2="14" stroke="{BLUE_LT}" stroke-width="0.9" stroke-dasharray="6 4"/>
<circle cx="476" cy="14" r="2.2" fill="{RED}"/><circle cx="524" cy="14" r="2.2" fill="{RED}"/>
<g class="spin">
  <polygon points="500,3 503,11 511,14 503,17 500,25 497,17 489,14 497,11" fill="none" stroke="{RED}" stroke-width="1.2"/>
  <circle cx="500" cy="14" r="2" fill="{RED}"/>
</g>
'''
    write("divider.svg", svg(W, H, body, "Engraved nautical compass divider", style))


# ==============================================================================
# 3. SHEET 01: 4-FLOOR LIGHTHOUSE CROSS-SECTION (Interior Room Details + Ascending Lift Dot)
# ==============================================================================
def build_cross_section():
    W, H = 1000, 504
    cx = 232
    defs, frame = drafting_sheet(W, H, "SHEET 01", "LIGHTHOUSE SECTION  //  CRAFT & TECHNICAL ANATOMY", "ELEVATION A-A  ·  1:50", "cs")
    extra_defs = f'''
  <filter id="csBlur" x="-25%" y="-35%" width="150%" height="170%"><feGaussianBlur stdDeviation="5"/></filter>
  <linearGradient id="csBL" x1="1" y1="0.5" x2="0" y2="0.5">
    <stop offset="0%" stop-color="{AMBER}" stop-opacity="0.54"/>
    <stop offset="45%" stop-color="{RED}" stop-opacity="0.18"/>
    <stop offset="100%" stop-color="{RED}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="csBR" x1="0" y1="0.5" x2="1" y2="0.5">
    <stop offset="0%" stop-color="{AMBER}" stop-opacity="0.50"/>
    <stop offset="45%" stop-color="{RED}" stop-opacity="0.16"/>
    <stop offset="100%" stop-color="{RED}" stop-opacity="0"/>
  </linearGradient>
'''

    rays = []
    for idx, angle_deg in enumerate([-20, -13, -6, 0, 6, 13, 20]):
        rad = math.radians(angle_deg)
        dly = f"{abs(idx - 3) * 0.25:.2f}s"
        x1l, y1l = cx - 22, 122 + angle_deg * 0.25
        x2l, y2l = cx - 170, 122 + math.tan(rad) * 162
        rays.append(f'<line x1="{x1l:.1f}" y1="{y1l:.1f}" x2="{x2l:.1f}" y2="{y2l:.1f}" stroke="{RED}" stroke-width="1.05" class="ray" style="animation-delay:{dly}"/>')
        x1r, y1r = cx + 22, 122 + angle_deg * 0.25
        x2r, y2r = cx + 114, 122 + math.tan(rad) * 100
        rays.append(f'<line x1="{x1r:.1f}" y1="{y1r:.1f}" x2="{x2r:.1f}" y2="{y2r:.1f}" stroke="{RED}" stroke-width="0.95" class="ray" style="animation-delay:{dly}"/>')

    stairs = []
    for floor_y in [212, 298, 384]:
        stairs.append(
            f'<path d="M {cx-24} {floor_y} Q {cx} {floor_y-16} {cx+24} {floor_y-28}" fill="none" stroke="{INK}" stroke-width="1.25"/>'
            f'<path d="M {cx-24} {floor_y+12} Q {cx} {floor_y-4} {cx+24} {floor_y-16}" fill="none" stroke="{INK}" stroke-width="1.05"/>'
        )
        for sx in range(-18, 22, 7):
            sy = floor_y - (sx + 24) * 0.52
            stairs.append(f'<line x1="{cx+sx}" y1="{sy:.1f}" x2="{cx+sx}" y2="{sy+11:.1f}" stroke="{BLUE}" stroke-width="0.75"/>')

    # Tiny engraved interior architectural equipment inside each cutaway chamber!
    interiors = f'''
  <!-- Level III Watch Room: tiny API server rack + console -->
  <rect x="{cx+8}" y="218" width="13" height="22" fill="{PAPER2}" stroke="{INK}" stroke-width="0.9"/>
  <line x1="{cx+10}" y1="223" x2="{cx+19}" y2="223" stroke="{RED}" stroke-width="1"/>
  <line x1="{cx+10}" y1="228" x2="{cx+19}" y2="228" stroke="{BLUE}" stroke-width="0.9"/>
  <line x1="{cx+10}" y1="233" x2="{cx+19}" y2="233" stroke="{BLUE}" stroke-width="0.9"/>
  <!-- Level II Drafting Table: angled easel & tiny wireframe cube -->
  <line x1="{cx-25}" y1="335" x2="{cx-10}" y2="322" stroke="{INK}" stroke-width="1.1"/>
  <line x1="{cx-18}" y1="329" x2="{cx-18}" y2="335" stroke="{INK}" stroke-width="1"/>
  <rect x="{cx+10}" y="316" width="11" height="11" fill="none" stroke="{RED}" stroke-width="1"/>
  <!-- Level I Engine Room: twin cloud/network patch cabinets -->
  <rect x="{cx-30}" y="402" width="14" height="26" fill="url(#hatch_cs)" stroke="{INK}" stroke-width="0.9"/>
  <rect x="{cx+15}" y="402" width="14" height="26" fill="url(#hatch_cs)" stroke="{INK}" stroke-width="0.9"/>
'''

    elev_marks = []
    for ey, label in [(149, "+24.0m"), (242, "+16.0m"), (336, "+8.0m"), (444, "±0.0m")]:
        elev_marks.append(
            f'<line x1="80" y1="{ey}" x2="{cx-56}" y2="{ey}" stroke="{BLUE_LT}" stroke-width="0.65" stroke-dasharray="3 3"/>'
            f'<polygon points="94,{ey} 90,{ey-6} 98,{ey-6}" fill="{INK}"/>'
            + txt(84, ey - 3, label, 7.5, BLUE, "end", "m", "600")
        )

    floors = [
        (122, "LEVEL IV  ·  FRESNEL LENS", "AI, Deep Learning & RAG",
         "PyTorch  ·  TensorFlow  ·  LangChain  ·  ChromaDB  ·  Hugging Face",
         "Neural phishing classifiers, context-grounded PDF retrieval & transformer labs.", RED),
        (222, "LEVEL III  ·  WATCH ROOM", "Backend APIs & Multi-Provider Systems",
         "Python  ·  FastAPI  ·  PostgreSQL  ·  REST APIs  ·  Next.js  ·  pytest",
         "Async FastAPI services, live WHOIS/SSL enrichment & BYOK multi-LLM routing.", INK),
        (320, "LEVEL II  ·  DRAFTING TABLE", "3D Modeling, Rigging & Design",
         "Blender  ·  Three.js  ·  Orthographic Modeling  ·  Character Rigs",
         "Solo freelance architectural exteriors, stylized character rigs & design leadership.", INK),
        (418, "LEVEL I  ·  ENGINE ROOM", "Cloud, Systems & Networking",
         "Docker  ·  AWS Cloud  ·  Cisco Networking  ·  GitHub Actions  ·  Alembic",
         "Containerised services, automated CI/test gates & verified cloud/network foundations.", BLUE),
    ]

    callouts = []
    for idx, (fy, tag, title, stack, desc, col) in enumerate(floors):
        start_x = cx + 40 if fy == 122 else (cx + 46 if fy == 222 else (cx + 54 if fy == 320 else cx + 62))
        callouts.append(
            f'<circle cx="{start_x}" cy="{fy}" r="5.5" fill="none" stroke="{col}" stroke-width="1" class="nodeP" style="animation-delay:{idx*0.5:.1f}s"/>'
            f'<circle cx="{start_x}" cy="{fy}" r="3" fill="{col}"/>'
            f'<line x1="{start_x}" y1="{fy}" x2="418" y2="{fy}" stroke="{col}" stroke-width="1.2" stroke-dasharray="5 4" class="flow"/>'
            f'<polygon points="414,{fy-3.5} 422,{fy} 414,{fy+3.5}" fill="{col}"/>'
            f'<line x1="434" y1="{fy-32}" x2="434" y2="{fy+38}" stroke="{col}" stroke-width="2.5"/>'
            + txt(450, fy - 18, tag, 10, RED if col == RED else BLUE, "start", "m", "700", 'letter-spacing="1.4"')
            + txt(450, fy + 4, title, 18.5, INK, "start", "f", "700")
            + txt(450, fy + 22, stack, 11, RED if col == RED else BLUE, "start", "m", "600")
            + txt(450, fy + 38, desc, 12, INK, "start", "s", "400", 'opacity="0.82"')
        )

    style = (
        ".ringSlow{animation:sp 42s linear infinite;transform-origin:232px 122px}"
        ".ringRev{animation:spr 56s linear infinite;transform-origin:232px 122px}"
        "@keyframes sp{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
        "@keyframes spr{from{transform:rotate(360deg)}to{transform:rotate(0deg)}}"
        ".csBeamL{animation:cbL 7s ease-in-out infinite}@keyframes cbL{0%,100%{opacity:.78}50%{opacity:.22}}"
        ".csBeamR{animation:cbR 7s ease-in-out infinite}@keyframes cbR{0%,100%{opacity:.22}50%{opacity:.78}}"
        ".ray{animation:ry 4.2s ease-in-out infinite}@keyframes ry{0%,100%{opacity:.78}50%{opacity:.25}}"
        ".lens{animation:ln 3.6s ease-in-out infinite}@keyframes ln{0%,100%{opacity:1}50%{opacity:.52}}"
        ".flow{animation:fw 2.2s linear infinite}@keyframes fw{from{stroke-dashoffset:18}to{stroke-dashoffset:0}}"
        ".nodeP{animation:np 2.6s ease-in-out infinite}@keyframes np{0%,100%{opacity:.85}50%{opacity:.15}}"
    )

    body = f'''
{frame}
<g filter="url(#csBlur)">
  <polygon points="{cx-18},112 {cx-168},66 {cx-168},178 {cx-18},132" fill="url(#csBL)" class="csBeamL"/>
  <polygon points="{cx+18},112 {cx+112},86 {cx+112},158 {cx+18},132" fill="url(#csBR)" class="csBeamR"/>
</g>

<g class="ringSlow">
  <circle cx="{cx}" cy="122" r="76" fill="none" stroke="{BLUE_LT}" stroke-width="0.95" stroke-dasharray="8 6"/>
  <circle cx="{cx+76}" cy="122" r="2.5" fill="{RED}"/>
</g>
<g class="ringRev">
  <circle cx="{cx}" cy="122" r="124" fill="none" stroke="{BLUE_LT}" stroke-width="0.75" stroke-dasharray="16 8 3 8"/>
</g>
<path d="M {cx-162} 66 A 172 172 0 0 0 {cx-162} 178" fill="none" stroke="{RED}" stroke-width="1.2"/>
<polygon points="{cx-162},62 {cx-166},71 {cx-158},71" fill="{RED}"/>
<polygon points="{cx-162},182 {cx-166},173 {cx-158},173" fill="{RED}"/>
{txt(44, 126, "40°", 10, RED, "middle")}

<g>{"".join(rays)}</g>
<line x1="{cx}" y1="54" x2="{cx}" y2="472" stroke="{BLUE_LT}" stroke-width="0.9" stroke-dasharray="10 4 2 4"/>

<line x1="{cx}" y1="58" x2="{cx}" y2="78" stroke="{INK}" stroke-width="2"/>
<circle cx="{cx}" cy="78" r="3.5" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>
<path d="M {cx-24} 102 Q {cx} 76 {cx+24} 102 Z" fill="url(#hatch_cs)" stroke="{INK}" stroke-width="1.6"/>
<rect x="{cx-22}" y="102" width="44" height="40" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>
<g class="lens">
  <ellipse cx="{cx}" cy="122" rx="14" ry="16" fill="url(#redHatch_cs)" stroke="{RED}" stroke-width="1.8"/>
  <ellipse cx="{cx}" cy="122" rx="8" ry="11" fill="none" stroke="{RED}" stroke-width="1.2"/>
  <ellipse cx="{cx}" cy="122" rx="3.5" ry="5" fill="{RED}"/>
</g>
<rect x="{cx-36}" y="142" width="72" height="7" fill="{PAPER2}" stroke="{INK}" stroke-width="1.4"/>
<rect x="{cx-34}" y="132" width="68" height="10" fill="none" stroke="{INK}" stroke-width="1"/>
<line x1="{cx-22}" y1="132" x2="{cx-22}" y2="142" stroke="{INK}" stroke-width="0.9"/>
<line x1="{cx}"    y1="132" x2="{cx}"    y2="142" stroke="{INK}" stroke-width="0.9"/>
<line x1="{cx+22}" y1="132" x2="{cx+22}" y2="142" stroke="{INK}" stroke-width="0.9"/>

<polygon points="{cx-30},149 {cx+30},149 {cx+52},444 {cx-52},444" fill="url(#hatch_cs)" stroke="{INK}" stroke-width="1.8"/>
<polygon points="{cx-21},156 {cx+21},156 {cx+38},444 {cx-38},444" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>

<!-- Keeper Cottage Annex on Right Base -->
<rect x="{cx+46}" y="394" width="46" height="50" fill="{PAPER2}" stroke="{INK}" stroke-width="1.3"/>
<polygon points="{cx+44},394 {cx+96},394 {cx+86},382 {cx+44},382" fill="url(#hatch_cs)" stroke="{INK}" stroke-width="1.2"/>
<rect x="{cx+62}" y="414" width="12" height="16" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>

<line x1="{cx-25}" y1="242" x2="{cx+25}" y2="242" stroke="{INK}" stroke-width="2.2"/>
<line x1="{cx-31}" y1="336" x2="{cx+31}" y2="336" stroke="{INK}" stroke-width="2.2"/>
<line x1="{cx-37}" y1="430" x2="{cx+37}" y2="430" stroke="{INK}" stroke-width="2.2"/>

<rect x="{cx-3}" y="156" width="6" height="274" fill="{PAPER2}" stroke="{INK}" stroke-width="1"/>
{"".join(stairs)}
{interiors}
<!-- Smooth Ascending Energy Indicator Traveling Up the Central Shaft (Level I -> Level IV) -->
<circle cx="{cx}" cy="422" r="3.8" fill="{RED}" stroke="{PAPER}" stroke-width="1.2">
  <animate attributeName="cy" values="424;328;232;162;424" keyTimes="0;0.3;0.6;0.88;1" dur="9s" repeatCount="indefinite"
           calcMode="spline" keySplines="0.4 0 0.2 1;0.4 0 0.2 1;0.4 0 0.2 1;0.4 0 0.2 1"/>
</circle>

{"".join(elev_marks)}
<path d="M 38 444 L 116 426 L 166 432 L {cx-52} 444 L {cx+96} 444 L 352 436 L 378 444 L 378 470 L 38 470 Z" fill="url(#hatch_cs)" stroke="{INK}" stroke-width="1.4"/>
<line x1="38" y1="444" x2="378" y2="444" stroke="{INK}" stroke-width="1.6"/>

<line x1="36" y1="102" x2="36" y2="444" stroke="{BLUE}" stroke-width="0.9"/>
<line x1="30" y1="102" x2="42" y2="102" stroke="{BLUE}" stroke-width="1"/>
<line x1="30" y1="444" x2="42" y2="444" stroke="{BLUE}" stroke-width="1"/>
<text x="29" y="276" class="m" font-size="8.8" fill="{BLUE}" text-anchor="middle" transform="rotate(-90 29 276)" letter-spacing="1.2">FULL-STACK ELEVATION</text>

{"".join(callouts)}
'''
    write("cross-section.svg", svg(W, H, body, "Animated 4-floor architectural lighthouse cross-section with interior room drawings and ascending indicator", style, defs + extra_defs))


# ==============================================================================
# 4. SHEET 02: 4 DISTINCT FLAGSHIP SPEC PLATES WITH REAL GLIDING DATA PACKETS
# ==============================================================================
def build_spec_plates():
    W, H = 1000, 492
    defs, frame = drafting_sheet(W, H, "SHEET 02", "ENGINEERING SPECIFICATION PLATES", "4 FLAGSHIP SYSTEMS + INDEX", "sp")

    # Fig 2A: SafeSurf with animated packet gliding URL -> SSL -> DNN
    schem_a = f'''
<rect x="28" y="62" width="118" height="134" fill="{PAPER2}" stroke="{INK}" stroke-width="1"/>
<rect x="38" y="74" width="98" height="18" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>
{txt(87, 86.5, "URL INPUT", 8.5, INK, "middle")}
<path id="pa1" d="M 87 92 L 87 106 L 114 106 L 114 130 L 87 146" fill="none" stroke="{RED}" stroke-width="1.1" stroke-dasharray="3 2" class="flow"/>
<path d="M 87 92 L 87 106 L 60 106 L 60 130 L 87 146" fill="none" stroke="{INK}" stroke-width="1.1" stroke-dasharray="3 2" class="flow"/>
<rect x="38" y="106" width="44" height="22" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>{txt(60, 120, "LEX", 8, BLUE, "middle")}
<rect x="92" y="106" width="44" height="22" fill="{PAPER}" stroke="{RED}" stroke-width="1"/>{txt(114, 120, "SSL", 8, RED, "middle")}
<circle r="3" fill="{RED}"><animateMotion dur="2.6s" repeatCount="indefinite" path="M 87 92 L 87 106 L 114 106 L 114 130 L 87 146"/></circle>
<circle cx="87" cy="155" r="18" fill="none" stroke="{RED}" stroke-width="1" class="pulse"/>
<circle cx="87" cy="155" r="14" fill="url(#redHatch_sp)" stroke="{RED}" stroke-width="1.4"/>
{txt(87, 158.5, "DNN", 8.5, RED, "middle")}
{txt(87, 186, "FIG. 2A · PHISH", 8, BLUE, "middle")}
'''

    # Fig 2B: RAG Document Chatbot with gliding embedding packet PDF -> ChromaDB -> Q&A
    schem_b = f'''
<rect x="520" y="62" width="118" height="134" fill="{PAPER2}" stroke="{INK}" stroke-width="1"/>
<rect x="532" y="74" width="32" height="42" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>
<line x1="538" y1="84" x2="558" y2="84" stroke="{RED}" stroke-width="1.2"/>
<line x1="538" y1="92" x2="554" y2="92" stroke="{BLUE}" stroke-width="1"/>
<line x1="538" y1="100" x2="558" y2="100" stroke="{BLUE}" stroke-width="1"/>
<path d="M 564 95 L 604 95 L 604 136" fill="none" stroke="{RED}" stroke-width="1.3" stroke-dasharray="4 3" class="flow"/>
<ellipse cx="604" cy="82" rx="18" ry="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>
<path d="M 586 82 L 586 114 A 18 6 0 0 0 622 114 L 622 82" fill="url(#hatch_sp)" stroke="{INK}" stroke-width="1.2"/>
<ellipse cx="604" cy="98" rx="18" ry="5" fill="none" stroke="{RED}" stroke-width="1.2" class="pulse"/>
<circle r="3" fill="{RED}"><animateMotion dur="2.8s" repeatCount="indefinite" path="M 564 95 L 604 95 L 604 136"/></circle>
<rect x="532" y="136" width="94" height="24" fill="{PAPER}" stroke="{RED}" stroke-width="1.2"/>
{txt(579, 151.5, "GROUNDED Q&A", 8, RED, "middle")}
{txt(579, 186, "FIG. 2B · CHROMA", 8, BLUE, "middle")}
'''

    # Fig 2C: Quote Copilot (emailerss) with gliding packet A/B/C -> BYOK+PGSQL -> 114 Tests
    schem_c = f'''
<rect x="28" y="258" width="118" height="134" fill="{PAPER2}" stroke="{INK}" stroke-width="1"/>
<rect x="36" y="270" width="28" height="18" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>{txt(50, 282, "A", 9, INK, "middle")}
<rect x="73" y="270" width="28" height="18" fill="{PAPER}" stroke="{RED}" stroke-width="1"/>{txt(87, 282, "B", 9, RED, "middle")}
<rect x="110" y="270" width="28" height="18" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>{txt(124, 282, "C", 9, INK, "middle")}
<line x1="50" y1="288" x2="87" y2="310" stroke="{INK}" stroke-width="1.1" stroke-dasharray="4 3" class="flow"/>
<line x1="87" y1="288" x2="87" y2="310" stroke="{RED}" stroke-width="1.3" stroke-dasharray="4 3" class="flow"/>
<line x1="124" y1="288" x2="87" y2="310" stroke="{INK}" stroke-width="1.1" stroke-dasharray="4 3" class="flow"/>
<rect x="44" y="310" width="86" height="24" fill="{INK}"/>
{txt(87, 325.5, "BYOK + PGSQL", 8.2, PAPER, "middle")}
<line x1="87" y1="334" x2="87" y2="348" stroke="{RED}" stroke-width="1.3" stroke-dasharray="3 2" class="flow"/>
<circle r="3" fill="{RED}"><animateMotion dur="2.5s" repeatCount="indefinite" path="M 87 288 L 87 348"/></circle>
<rect x="40" y="348" width="94" height="18" fill="{PAPER}" stroke="{RED}" stroke-width="1" class="pulse"/>
{txt(87, 360, "114 TESTS PASS", 8, RED, "middle")}
{txt(87, 382, "FIG. 2C · SAAS", 8, BLUE, "middle")}
'''

    # Fig 2D: LLMs from Scratch — Causal Attention Matrix Wave
    attn_cells = []
    for r in range(4):
        for c in range(4):
            cx_cell = 547 + c * 16
            cy_cell = 276 + r * 16
            if c <= r:
                dly = f"{(r + c) * 0.28:.2f}s"
                fill = RED if r == c else BLUE
                attn_cells.append(
                    f'<rect x="{cx_cell}" y="{cy_cell}" width="14" height="14" fill="{fill}" stroke="{INK}" stroke-width="0.9" '
                    f'class="cellW" style="animation-delay:{dly}"/>'
                )
            else:
                attn_cells.append(f'<rect x="{cx_cell}" y="{cy_cell}" width="14" height="14" fill="none" stroke="{BLUE_LT}" stroke-width="0.6" stroke-dasharray="2 2"/>')
    schem_d = f'''
<rect x="520" y="258" width="118" height="134" fill="{PAPER2}" stroke="{INK}" stroke-width="1"/>
{"".join(attn_cells)}
{txt(579, 358, "CAUSAL MASK · QKᵀ", 8, INK, "middle")}
{txt(579, 382, "FIG. 2D · GPT", 8, BLUE, "middle")}
'''

    plates = [
        (164, 78,  "PLATE A  ·  PUBLIC REPO", "SafeSurf", "SHIPPED",
         "Real-time phishing URL classifier pairing a",
         "TensorFlow DNN with live WHOIS, SSL &",
         "domain-age signals over FastAPI.",
         "Python · TensorFlow · FastAPI · WHOIS/SSL"),
        (656, 78,  "PLATE B  ·  PUBLIC REPO", "RAG Document Chatbot", "SHIPPED",
         "Context-grounded PDF Q&A pipeline using",
         "semantic chunking, Hugging Face dense",
         "embeddings & local ChromaDB retrieval.",
         "Python · LangChain · ChromaDB · Hugging Face"),
        (164, 274, "PLATE C  ·  PRIVATE SAAS", "Quote Copilot (emailerss)", "114 TESTS",
         "Multi-provider BYOK quote intake & email",
         "automation SaaS on FastAPI, PostgreSQL",
         "with Alembic, embeddings & Next.js UI.",
         "FastAPI · PostgreSQL · Next.js · TypeScript"),
        (656, 274, "PLATE D  ·  DEEP LEARNING", "LLMs from Scratch", "PYTORCH",
         "Ground-up PyTorch implementation of",
         "tokenization, causal multi-head attention",
         "& transformer training loops via uv.",
         "Python · PyTorch · Transformers · uv"),
    ]

    plate_txt = []
    for x, y, kicker, title, stamp, l1, l2, l3, stack in plates:
        plate_txt.append(
            txt(x, y, kicker, 9.5, RED, "start", "m", "700", 'letter-spacing="1.1"')
            + f'<rect x="{x+242}" y="{y-12}" width="66" height="17" fill="none" stroke="{RED}" stroke-width="1"/>'
            + txt(x + 275, y - 0.5, stamp, 8.5, RED, "middle")
            + txt(x, y + 26, title, 19.5, INK, "start", "f", "700")
            + txt(x, y + 49, l1, 12.5, INK, "start", "s", "400")
            + txt(x, y + 66, l2, 12.5, INK, "start", "s", "400")
            + txt(x, y + 83, l3, 12.5, INK, "start", "s", "400")
            + f'<line x1="{x}" y1="{y+97}" x2="{x+308}" y2="{y+97}" stroke="{RULE}" stroke-width="1"/>'
            + txt(x, y + 112, stack, 10, BLUE, "start", "m", "600")
        )

    style = (
        ".flow{animation:fw 1.8s linear infinite}@keyframes fw{from{stroke-dashoffset:14}to{stroke-dashoffset:0}}"
        ".pulse{animation:pl 2.6s ease-in-out infinite}@keyframes pl{0%,100%{opacity:1}50%{opacity:.35}}"
        ".cellW{animation:cw 3.2s ease-in-out infinite}@keyframes cw{0%,100%{opacity:.9}50%{opacity:.22}}"
        ".reticle{animation:sp 24s linear infinite;transform-origin:500px 236px}@keyframes sp{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
    )

    body = f'''
{frame}
<line x1="500" y1="42" x2="500" y2="418" stroke="{INK}" stroke-width="1.1"/>
<line x1="16" y1="236" x2="{W-16}" y2="236" stroke="{INK}" stroke-width="1.1"/>
<g class="reticle">
  <circle cx="500" cy="236" r="9" fill="{PAPER}" stroke="{RED}" stroke-width="1.1" stroke-dasharray="4 3"/>
</g>
<circle cx="500" cy="236" r="2.2" fill="{RED}"/>
{schem_a}{schem_b}{schem_c}{schem_d}
{"".join(plate_txt)}
<line x1="16" y1="418" x2="{W-16}" y2="418" stroke="{INK}" stroke-width="1.1"/>
<rect x="28" y="428" width="944" height="36" fill="{PAPER2}" stroke="{INK}" stroke-width="0.9"/>
<rect x="28" y="428" width="128" height="36" fill="{INK}"/>
{txt(92, 450, "ALSO BUILT", 9, PAPER, "middle", "m", "800", 'letter-spacing="1.2"')}
{txt(170, 450, "CrimeRate AI", 11.5, INK, "start", "f", "700")}
{txt(264, 450, "(Python · Pandas · City ML Forecasting)", 10.5, BLUE, "start", "s", "400")}
{txt(536, 450, "·", 12, RED, "middle")}
{txt(554, 450, "ITMS NMMC Field Survey", 11.5, INK, "start", "f", "700")}
{txt(712, 450, "(Tata × Honeycomb · 4 Junctions)", 10.5, BLUE, "start", "s", "400")}
'''
    write("blueprints-work.svg", svg(W, H, body, "Four distinct engineering specification plates with gliding data packets", style, defs))


# ==============================================================================
# 5. SHEET 03 (NEW!): END-TO-END SYSTEM ARCHITECTURE CIRCUIT BLUEPRINT
#    Full-width animated drafting circuit with gliding data packets across 5 stages
# ==============================================================================
def build_system_blueprint():
    W, H = 1000, 342
    defs, frame = drafting_sheet(W, H, "SHEET 03", "END-TO-END AI & BACKEND CIRCUIT BLUEPRINT", "LIVE DATAFLOW SCHEMATIC", "sb")

    # Circuit trace paths connecting Stage 1 (Intake) -> Stage 2 (FastAPI) -> Stage 3 (3 AI Engines) -> Stage 4 (Data) -> Stage 5 (CI/Ship)
    traces = [
        ("t1", "M 164 114 L 224 114 L 224 186 L 260 186", INK,  0.0, 3.4),
        ("t2", "M 164 186 L 260 186",                      RED,  0.6, 2.4),
        ("t3", "M 164 258 L 224 258 L 224 186 L 260 186", BLUE, 1.2, 3.4),
        ("t4", "M 392 186 L 428 186 L 428 114 L 468 114", RED,  0.3, 3.2),
        ("t5", "M 392 186 L 468 186",                      TEAL, 1.0, 2.6),
        ("t6", "M 392 186 L 428 186 L 428 258 L 468 258", INK,  1.7, 3.2),
        ("t7", "M 648 114 L 686 114 L 686 144 L 716 144", RED,  0.5, 2.8),
        ("t8", "M 648 186 L 686 186 L 686 226 L 716 226", TEAL, 1.2, 2.8),
        ("t9", "M 648 258 L 686 258 L 686 226 L 716 226", INK,  1.9, 2.8),
        ("t10","M 836 144 L 864 144 L 864 186 L 882 186", BLUE, 0.8, 2.6),
        ("t11","M 836 226 L 864 226 L 864 186 L 882 186", RED,  1.6, 2.6),
    ]
    trace_svg = []
    for tid, d, col, dly, dur in traces:
        trace_svg.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.35" stroke-dasharray="5 3" class="flow"/>')
        trace_svg.append(
            f'<circle r="3.2" fill="{col}" stroke="{PAPER}" stroke-width="1">'
            f'<animateMotion dur="{dur}s" begin="{dly}s" repeatCount="indefinite" path="{d}"/></circle>'
        )

    style = (
        ".flow{animation:fw 2.2s linear infinite}@keyframes fw{from{stroke-dashoffset:16}to{stroke-dashoffset:0}}"
        ".pulse{animation:pl 2.8s ease-in-out infinite}@keyframes pl{0%,100%{opacity:1}50%{opacity:.4}}"
    )

    body = f'''
{frame}
<!-- Stage Column Headers -->
{txt(98,  68, "01 · INTAKE",      9, BLUE, "middle", "m", "800", 'letter-spacing="1"')}
{txt(326, 68, "02 · API GATEWAY", 9, RED,  "middle", "m", "800", 'letter-spacing="1"')}
{txt(558, 68, "03 · AI ENGINES",  9, INK,  "middle", "m", "800", 'letter-spacing="1"')}
{txt(776, 68, "04 · DATA LAYER",  9, TEAL, "middle", "m", "800", 'letter-spacing="1"')}
{txt(928, 68, "05 · SHIP",        9, RED,  "middle", "m", "800", 'letter-spacing="1"')}

<!-- Flowing Traces + Gliding Data Packets -->
{"".join(trace_svg)}

<!-- Stage 1: Intake Blocks -->
<rect x="34" y="92"  width="130" height="44" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>
{txt(99, 111, "URL / WEB", 10.5, INK, "middle")}{txt(99, 126, "Phishing & APIs", 9, BLUE, "middle", "s", "400")}

<rect x="34" y="164" width="130" height="44" fill="{PAPER}" stroke="{RED}" stroke-width="1.3"/>
{txt(99, 183, "PDF DOCS", 10.5, RED, "middle")}{txt(99, 198, "Chunk & Embed", 9, BLUE, "middle", "s", "400")}

<rect x="34" y="236" width="130" height="44" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>
{txt(99, 255, "RFQ / MAIL", 10.5, INK, "middle")}{txt(99, 270, "Next.js + TS UI", 9, BLUE, "middle", "s", "400")}

<!-- Stage 2: FastAPI Core Gateway -->
<rect x="260" y="132" width="132" height="108" fill="{INK}"/>
<rect x="265" y="137" width="122" height="98" fill="none" stroke="{PAPER}" stroke-width="0.7" stroke-dasharray="3 2"/>
{txt(326, 160, "FASTAPI", 14, PAPER, "middle", "f", "700")}
{txt(326, 178, "ASYNC GATEWAY", 8.5, AMBER, "middle")}
<line x1="276" y1="190" x2="376" y2="190" stroke="{BLUE_LT}" stroke-width="0.7"/>
{txt(326, 206, "Pydantic Schemas", 9, PAPER, "middle", "s", "400")}
{txt(326, 222, "REST · Auth · Logs", 9, PAPER2, "middle", "s", "400")}

<!-- Stage 3: 3 Parallel AI Engines -->
<rect x="468" y="88"  width="180" height="52" fill="{PAPER2}" stroke="{RED}" stroke-width="1.3"/>
<rect x="468" y="88"  width="6"   height="52" fill="{RED}"/>
{txt(486, 109, "TENSORFLOW DNN", 10, RED)}{txt(486, 126, "SafeSurf + Live WHOIS/SSL", 10, INK, "start", "s", "500")}

<rect x="468" y="160" width="180" height="52" fill="{PAPER2}" stroke="{TEAL}" stroke-width="1.3"/>
<rect x="468" y="160" width="6"   height="52" fill="{TEAL}"/>
{txt(486, 181, "RAG RETRIEVAL", 10, TEAL)}{txt(486, 198, "LangChain + HF Embeddings", 10, INK, "start", "s", "500")}

<rect x="468" y="232" width="180" height="52" fill="{PAPER2}" stroke="{INK}" stroke-width="1.3"/>
<rect x="468" y="232" width="6"   height="52" fill="{INK}"/>
{txt(486, 253, "BYOK LLM ROUTER", 10, INK)}{txt(486, 270, "Zero Lock-In · PyTorch Core", 10, BLUE, "start", "s", "500")}

<!-- Stage 4: Persistence Layer -->
<rect x="716" y="110" width="120" height="68" fill="url(#hatch_sb)" stroke="{INK}" stroke-width="1.3"/>
<rect x="722" y="116" width="108" height="56" fill="{PAPER}"/>
{txt(776, 138, "POSTGRESQL", 10, INK, "middle")}{txt(776, 155, "Alembic Migrations", 9, BLUE, "middle", "s", "400")}

<rect x="716" y="192" width="120" height="68" fill="url(#tealHatch_sb)" stroke="{TEAL}" stroke-width="1.3"/>
<rect x="722" y="198" width="108" height="56" fill="{PAPER}"/>
{txt(776, 220, "CHROMADB", 10, TEAL, "middle")}{txt(776, 237, "Dense Vector Store", 9, BLUE, "middle", "s", "400")}

<!-- Stage 5: Quality Gate & Deploy -->
<rect x="882" y="132" width="88" height="108" fill="{PAPER}" stroke="{RED}" stroke-width="1.5"/>
<rect x="882" y="132" width="88" height="22" fill="{RED}"/>
{txt(926, 146.5, "CI GATE", 9, PAPER, "middle")}
{txt(926, 174, "114 pytest", 9.5, INK, "middle")}
{txt(926, 192, "Ruff Lint", 9.5, BLUE, "middle")}
{txt(926, 210, "TS Check", 9.5, BLUE, "middle")}
{txt(926, 228, "Docker", 9.5, RED, "middle", "m pulse", "800")}

<!-- Bottom Schematic Caption -->
<line x1="34" y1="302" x2="966" y2="302" stroke="{RULE}" stroke-width="0.9"/>
{txt(34, 317, "NOTE: UNIFIED REFERENCE ARCHITECTURE SYNTHESIZED ACROSS SAFESURF, RAG CHATBOT & QUOTE COPILOT.", 8.8, BLUE, "start", "m", "600")}
'''
    write("system-blueprint.svg", svg(W, H, body, "Full-width animated End-to-End AI and Backend Production Circuit Blueprint", style, defs))


# ==============================================================================
# 6. SHEET 04: BLENDER 3D ATELIER (Refined micro-details, zero version leak)
# ==============================================================================
def build_blender_atelier():
    W, H = 1000, 326
    defs, frame = drafting_sheet(W, H, "SHEET 04", "BLENDER 3D ATELIER  //  ORTHOGRAPHIC & RIGGING DRAFTING", "BLENDER · THREE.JS", "ba")
    extra_defs = '''
  <clipPath id="isoWipe">
    <rect x="352" y="64" width="140" height="174">
      <animate attributeName="width" values="18;278;278;18;18" keyTimes="0;0.42;0.55;0.92;1"
               dur="8s" calcMode="spline" keySplines="0.42 0 0.58 1; 0 0 1 1; 0.42 0 0.58 1; 0 0 1 1" repeatCount="indefinite"/>
    </rect>
  </clipPath>
'''
    style = (
        ".flow{animation:fw 2.6s linear infinite}@keyframes fw{from{stroke-dashoffset:16}to{stroke-dashoffset:0}}"
        ".breathe{animation:br 3.6s ease-in-out infinite;transform-origin:832px 170px}@keyframes br{0%,100%{transform:translateY(0)}50%{transform:translateY(-3.5px)}}"
        ".armL{animation:al 3.6s ease-in-out infinite;transform-origin:814px 128px}@keyframes al{0%,100%{transform:rotate(0deg)}50%{transform:rotate(6deg)}}"
        ".armR{animation:ar 3.6s ease-in-out infinite;transform-origin:850px 128px}@keyframes ar{0%,100%{transform:rotate(0deg)}50%{transform:rotate(-6deg)}}"
        ".joint{animation:jt 2.8s ease-in-out infinite}@keyframes jt{0%,100%{opacity:1}50%{opacity:.35}}"
    )
    body = f'''
{frame}
<line x1="340" y1="42" x2="340" y2="{H-16}" stroke="{INK}" stroke-width="1"/>
<line x1="668" y1="42" x2="668" y2="{H-16}" stroke="{INK}" stroke-width="1"/>

{txt(34, 68, "FIG. 4A  ·  ORTHOGRAPHIC EXTERIOR", 9.5, RED, "start", "m", "800", 'letter-spacing="1"')}
<line x1="56" y1="78" x2="284" y2="78" stroke="{BLUE_LT}" stroke-width="0.8"/>
<line x1="56" y1="74" x2="56" y2="82" stroke="{BLUE_LT}" stroke-width="0.8"/>
<line x1="284" y1="74" x2="284" y2="82" stroke="{BLUE_LT}" stroke-width="0.8"/>
{txt(170, 76, "TOP PLAN · QUAD TOPOLOGY", 7, BLUE, "middle")}
<rect x="56" y="86" width="228" height="42" fill="{PAPER2}" stroke="{INK}" stroke-width="1.2"/>
<rect x="122" y="94" width="96" height="26" fill="url(#hatch_ba)" stroke="{INK}" stroke-width="1"/>
<line x1="56"  y1="128" x2="56"  y2="162" stroke="{RED}" stroke-width="0.9" stroke-dasharray="4 3" class="flow"/>
<line x1="122" y1="128" x2="122" y2="148" stroke="{RED}" stroke-width="0.9" stroke-dasharray="4 3" class="flow"/>
<line x1="218" y1="128" x2="218" y2="148" stroke="{RED}" stroke-width="0.9" stroke-dasharray="4 3" class="flow"/>
<line x1="284" y1="128" x2="284" y2="162" stroke="{RED}" stroke-width="0.9" stroke-dasharray="4 3" class="flow"/>
<rect x="56" y="162" width="228" height="58" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>
<rect x="122" y="148" width="96" height="72" fill="{PAPER2}" stroke="{INK}" stroke-width="1.5"/>
<g stroke="{INK}" stroke-width="0.9" fill="none">
  <rect x="70" y="174" width="18" height="14"/><rect x="94" y="174" width="18" height="14"/>
  <rect x="70" y="194" width="18" height="14"/><rect x="94" y="194" width="18" height="14"/>
  <rect x="228" y="174" width="18" height="14"/><rect x="252" y="174" width="18" height="14"/>
  <rect x="228" y="194" width="18" height="14"/><rect x="252" y="194" width="18" height="14"/>
  <rect x="150" y="184" width="40" height="36" stroke="{RED}" stroke-width="1.3"/>
</g>
<line x1="36" y1="220" x2="314" y2="220" stroke="{INK}" stroke-width="1.8"/>
{txt(302, 215, "+X", 7.5, RED, "middle")}
{txt(34, 252, "Architectural 3D Modeling", 16, INK, "start", "f", "700")}
{txt(34, 272, "Solo freelance campus exteriors built from", 11.5, BLUE, "start", "s", "400")}
{txt(34, 288, "orthographic plans with clean topology.", 11.5, BLUE, "start", "s", "400")}

{txt(358, 68, "FIG. 4B  ·  WIREFRAME / SHADED PASS", 9.5, RED, "start", "m", "800", 'letter-spacing="1"')}
<rect x="358" y="82" width="292" height="144" fill="{PAPER2}" stroke="{INK}" stroke-width="1"/>
<line x1="376" y1="212" x2="376" y2="196" stroke="{INK}" stroke-width="1.1"/>
<line x1="376" y1="212" x2="392" y2="212" stroke="{RED}" stroke-width="1.1"/>
{txt(376, 193, "Z", 7, INK, "middle")}{txt(397, 214, "X", 7, RED, "middle")}
{txt(638, 96, "ORTHO", 7.5, BLUE, "end")}

<g fill="none" stroke="{BLUE}" stroke-width="1.05" stroke-linejoin="round">
  <polygon points="504,132 580,170 504,208 428,170"/>
  <polyline points="428,170 428,184 504,222 580,184 580,170"/>
  <line x1="504" y1="208" x2="504" y2="222"/>
  <polygon points="504,92 542,111 504,130 466,111"/>
  <polyline points="466,111 466,168 504,187 542,168 542,111"/>
  <line x1="504" y1="130" x2="504" y2="187"/>
  <g stroke="{RED}" stroke-width="1.3">
    <polygon points="504,154 526,165 504,176 482,165"/>
    <polyline points="482,165 482,186 504,197 526,186 526,165"/>
    <line x1="504" y1="176" x2="504" y2="197"/>
  </g>
</g>
<g clip-path="url(#isoWipe)" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round">
  <polygon points="504,132 580,170 504,208 428,170" fill="{PAPER}"/>
  <polygon points="428,170 504,208 504,222 428,184" fill="{PAPER2}"/>
  <polygon points="580,170 504,208 504,222 580,184" fill="url(#hatch_ba)"/>
  <polygon points="504,92 542,111 504,130 466,111" fill="{PAPER}"/>
  <polygon points="466,111 504,130 504,187 466,168" fill="{PAPER2}"/>
  <polygon points="542,111 504,130 504,187 542,168" fill="url(#hatch_ba)"/>
  <polygon points="504,154 526,165 504,176 482,165" fill="{PAPER}"/>
  <polygon points="482,165 504,176 504,197 482,186" fill="url(#redHatch_ba)" stroke="{RED}"/>
  <polygon points="526,165 504,176 504,197 526,186" fill="{RED}" stroke="{INK}"/>
</g>
<line x1="504" y1="82" x2="504" y2="226" stroke="{RED}" stroke-width="1.6">
  <animate attributeName="x1" values="370;630;630;370;370" keyTimes="0;0.42;0.55;0.92;1"
           dur="8s" calcMode="spline" keySplines="0.42 0 0.58 1; 0 0 1 1; 0.42 0 0.58 1; 0 0 1 1" repeatCount="indefinite"/>
  <animate attributeName="x2" values="370;630;630;370;370" keyTimes="0;0.42;0.55;0.92;1"
           dur="8s" calcMode="spline" keySplines="0.42 0 0.58 1; 0 0 1 1; 0.42 0 0.58 1; 0 0 1 1" repeatCount="indefinite"/>
</line>
{txt(358, 252, "Blender 3D & Three.js", 16, INK, "start", "f", "700")}
{txt(358, 272, "Real-time viewport lighting, shader nodes,", 11.5, BLUE, "start", "s", "400")}
{txt(358, 288, "and 2-day hands-on workshops (50–80 students).", 11.5, BLUE, "start", "s", "400")}

{txt(686, 68, "FIG. 4C  ·  ARMATURE & IK RIGGING", 9.5, RED, "start", "m", "800", 'letter-spacing="1"')}
<rect x="686" y="82" width="280" height="144" fill="{PAPER2}" stroke="{INK}" stroke-width="1"/>
<line x1="826" y1="88" x2="826" y2="220" stroke="{BLUE_LT}" stroke-width="0.8" stroke-dasharray="4 3"/>
<line x1="726" y1="212" x2="926" y2="212" stroke="{INK}" stroke-width="1.2"/>
{txt(702, 100, "IK: ON", 7.5, RED)}{txt(954, 100, "FBX", 7.5, BLUE, "end")}

<g class="breathe">
  <circle cx="826" cy="102" r="10" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>
  <polygon points="826,114 832,128 826,154 820,128" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>
  <polygon points="826,154 831,164 826,174 821,164" fill="url(#redHatch_ba)" stroke="{RED}" stroke-width="1.3"/>
  <line x1="808" y1="126" x2="844" y2="126" stroke="{INK}" stroke-width="1.5"/>
  <g class="armL">
    <polygon points="808,126 792,146 797,150 812,130" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>
    <polygon points="794,148 784,172 789,174 798,150" fill="{PAPER}" stroke="{BLUE}" stroke-width="1.2"/>
    <circle cx="786" cy="173" r="3.5" fill="{RED}" class="joint"/>
  </g>
  <g class="armR">
    <polygon points="844,126 860,146 855,150 840,130" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>
    <polygon points="858,148 868,172 863,174 854,150" fill="{PAPER}" stroke="{BLUE}" stroke-width="1.2"/>
    <circle cx="866" cy="173" r="3.5" fill="{RED}" class="joint"/>
  </g>
  <circle cx="826" cy="126" r="3" fill="{RED}"/>
  <circle cx="826" cy="154" r="3" fill="{INK}"/>
</g>
<polygon points="818,174 812,196 816,212 822,196" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>
<polygon points="834,174 840,196 836,212 830,196" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>
<circle cx="816" cy="212" r="3" fill="{RED}"/>
<circle cx="836" cy="212" r="3" fill="{RED}"/>

{txt(686, 252, "Character Rigging & Motion", 16, INK, "start", "f", "700")}
{txt(686, 272, "Mixamo FBX retargeting, custom IK/FK", 11.5, BLUE, "start", "s", "400")}
{txt(686, 288, "armatures & stylized character workflows.", 11.5, BLUE, "start", "s", "400")}
'''
    write("blender-atelier.svg", svg(W, H, body, "Blender 3D Atelier drafting sheet", style, defs + extra_defs))


# ==============================================================================
# 7. SHEET 05 (NEW!): NMMC ITMS 4-JUNCTION FIELD SURVEY ARCHITECTURAL BLUEPRINT
#    Top-down engraved intersection plan with live signal cycles, ANPR scan cones & vehicles!
#    Accurately reflects Sujal's real field observation & study role (zero false claims).
# ==============================================================================
def build_itms_survey():
    W, H = 1000, 354
    defs, frame = drafting_sheet(W, H, "SHEET 05", "ITMS FIELD SURVEY  //  4-JUNCTION URBAN TRAFFIC PLAN", "TATA × HONEYCOMB · NMMC", "it")

    # Intersection center at (240, 196) inside map panel x=[32..448], y=[64..328]
    jx, jy = 240, 196
    extra_defs = f'''
  <clipPath id="jClip"><rect x="32" y="64" width="416" height="262"/></clipPath>
  <linearGradient id="anprCone" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{RED}" stop-opacity="0.34"/>
    <stop offset="100%" stop-color="{RED}" stop-opacity="0.02"/>
  </linearGradient>
'''

    # Crosswalk zebra stripes on all 4 arms
    stripes = []
    for offset in range(-28, 32, 9):
        stripes.append(f'<rect x="{jx+offset}" y="{jy-56}" width="5" height="12" fill="{PAPER}" stroke="{INK}" stroke-width="0.6"/>')
        stripes.append(f'<rect x="{jx+offset}" y="{jy+44}" width="5" height="12" fill="{PAPER}" stroke="{INK}" stroke-width="0.6"/>')
        stripes.append(f'<rect x="{jx-56}" y="{jy+offset}" width="12" height="5" fill="{PAPER}" stroke="{INK}" stroke-width="0.6"/>')
        stripes.append(f'<rect x="{jx+44}" y="{jy+offset}" width="12" height="5" fill="{PAPER}" stroke="{INK}" stroke-width="0.6"/>')

    style = (
        ".sigG{animation:sG 6s step-end infinite}@keyframes sG{0%,48%{opacity:1}50%,100%{opacity:.18}}"
        ".sigR{animation:sR 6s step-end infinite}@keyframes sR{0%,48%{opacity:.18}50%,100%{opacity:1}}"
        ".scan{animation:sc 4.6s ease-in-out infinite;transform-origin:190px 146px}@keyframes sc{0%,100%{transform:rotate(-8deg);opacity:.85}50%{transform:rotate(10deg);opacity:.45}}"
        ".scan2{animation:sc2 4.6s ease-in-out infinite;transform-origin:290px 246px}@keyframes sc2{0%,100%{transform:rotate(8deg);opacity:.45}50%{transform:rotate(-10deg);opacity:.85}}"
        ".flow{animation:fw 2.4s linear infinite}@keyframes fw{from{stroke-dashoffset:16}to{stroke-dashoffset:0}}"
    )

    items = [
        ("01 · FIELD SCOPE", "Observed, studied & surveyed 4 Navi Mumbai junctions on-site for NMMC.", RED),
        ("02 · SIGNAL TIMING", "Documented adaptive traffic signal phases, queue lengths & peak flows.", INK),
        ("03 · ANPR & RLVD", "Mapped camera mounting angles, ANPR read zones & red-light violation lines.", TEAL),
        ("04 · GIS & eCHALLAN", "Recorded junction GIS layouts, feasibility notes & eChallan handoff flows.", BLUE),
    ]
    log_rows = []
    for i, (head, desc, col) in enumerate(items):
        ry = 114 + i * 54
        log_rows.append(
            f'<line x1="484" y1="{ry-14}" x2="484" y2="{ry+24}" stroke="{col}" stroke-width="2.5"/>'
            + txt(498, ry - 2, head, 9.5, col, "start", "m", "800", 'letter-spacing="1.1"')
            + txt(498, ry + 16, desc, 12, INK, "start", "s", "400")
        )

    body = f'''
{frame}
<!-- Left Top-Down Architectural Traffic Junction Blueprint -->
<rect x="32" y="64" width="416" height="262" fill="{PAPER2}" stroke="{INK}" stroke-width="1.3"/>
<g clip-path="url(#jClip)">
  <!-- Corner City Blocks (Cross-Hatched Architecture) -->
  <rect x="32"  y="64"  width="162" height="86" fill="url(#hatch_it)" stroke="{INK}" stroke-width="1"/>
  <rect x="286" y="64"  width="162" height="86" fill="url(#hatch_it)" stroke="{INK}" stroke-width="1"/>
  <rect x="32"  y="242" width="162" height="84" fill="url(#hatch_it)" stroke="{INK}" stroke-width="1"/>
  <rect x="286" y="242" width="162" height="84" fill="url(#hatch_it)" stroke="{INK}" stroke-width="1"/>

  <!-- Roadway Asphalt Surface -->
  <rect x="194" y="64"  width="92"  height="262" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>
  <rect x="32"  y="150" width="416" height="92"  fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>
  <rect x="195" y="151" width="90"  height="90"  fill="{PAPER}"/>

  <!-- Center Lane Dividers -->
  <line x1="{jx}" y1="64"  x2="{jx}" y2="{jy-58}" stroke="{BLUE}" stroke-width="1" stroke-dasharray="6 5"/>
  <line x1="{jx}" y1="{jy+58}" x2="{jx}" y2="326" stroke="{BLUE}" stroke-width="1" stroke-dasharray="6 5"/>
  <line x1="32"  y1="{jy}" x2="{jx-58}" y2="{jy}" stroke="{BLUE}" stroke-width="1" stroke-dasharray="6 5"/>
  <line x1="{jx+58}" y1="{jy}" x2="448" y2="{jy}" stroke="{BLUE}" stroke-width="1" stroke-dasharray="6 5"/>

  <!-- Red-Light Violation Detection (RLVD) Stop Lines -->
  <line x1="{jx-44}" y1="{jy-60}" x2="{jx-2}" y2="{jy-60}" stroke="{RED}" stroke-width="2"/>
  <line x1="{jx+2}"  y1="{jy+60}" x2="{jx+44}" y2="{jy+60}" stroke="{RED}" stroke-width="2"/>
  <line x1="{jx-60}" y1="{jy+2}"  x2="{jx-60}" y2="{jy+44}" stroke="{RED}" stroke-width="2"/>
  <line x1="{jx+60}" y1="{jy-44}" x2="{jx+60}" y2="{jy-2}"  stroke="{RED}" stroke-width="2"/>

  <!-- Crosswalks -->
  {"".join(stripes)}

  <!-- Center Traffic Rotary Marker -->
  <circle cx="{jx}" cy="{jy}" r="14" fill="none" stroke="{BLUE_LT}" stroke-width="1" stroke-dasharray="3 3"/>
  <circle cx="{jx}" cy="{jy}" r="3.5" fill="{INK}"/>

  <!-- Sweeping ANPR Camera Detection Cones (NW & SE poles) -->
  <g class="scan">
    <polygon points="190,146 254,164 218,208" fill="url(#anprCone)" stroke="{RED}" stroke-width="0.7" stroke-dasharray="3 2"/>
  </g>
  <g class="scan2">
    <polygon points="290,246 226,228 262,184" fill="url(#anprCone)" stroke="{RED}" stroke-width="0.7" stroke-dasharray="3 2"/>
  </g>

  <!-- Engraved Passing Vehicle Silhouettes (Animated along E-W and N-S lanes) -->
  <g>
    <rect x="-12" y="-5" width="24" height="10" rx="2" fill="{INK}"/>
    <rect x="-5" y="-3.5" width="10" height="7" rx="1" fill="{PAPER}"/>
    <animateMotion dur="7s" repeatCount="indefinite" path="M 16 218 L 464 218"/>
  </g>
  <g>
    <rect x="-12" y="-5" width="24" height="10" rx="2" fill="{BLUE}"/>
    <rect x="-5" y="-3.5" width="10" height="7" rx="1" fill="{PAPER}"/>
    <animateMotion dur="8.2s" begin="1.4s" repeatCount="indefinite" path="M 464 174 L 16 174"/>
  </g>
  <g>
    <rect x="-5" y="-12" width="10" height="24" rx="2" fill="{INK}"/>
    <rect x="-3.5" y="-5" width="7" height="10" rx="1" fill="{PAPER}"/>
    <animateMotion dur="6.8s" begin="2.8s" repeatCount="indefinite" path="M 218 48 L 218 344"/>
  </g>

  <!-- Animated Traffic Signal Heads (NW & SE poles) -->
  <rect x="180" y="132" width="14" height="24" rx="2" fill="{INK}"/>
  <circle cx="187" cy="139" r="3" fill="{RED}" class="sigR"/>
  <circle cx="187" cy="149" r="3" fill="{TEAL}" class="sigG"/>

  <rect x="286" y="236" width="14" height="24" rx="2" fill="{INK}"/>
  <circle cx="293" cy="243" r="3" fill="{RED}" class="sigG"/>
  <circle cx="293" cy="253" r="3" fill="{TEAL}" class="sigR"/>

  <!-- Plan Annotations inside corner blocks -->
  <rect x="44" y="76" width="114" height="20" fill="{PAPER}" stroke="{INK}" stroke-width="0.8"/>
  {txt(101, 89.5, "ANPR CAM · POLE 01", 7.8, RED, "middle")}
  <rect x="298" y="294" width="136" height="20" fill="{PAPER}" stroke="{INK}" stroke-width="0.8"/>
  {txt(366, 307.5, "GIS SURVEY · JUNCTION", 7.8, INK, "middle")}
</g>

<!-- Right Side Field Study Log -->
{txt(484, 78, "FIELD OBSERVATION & STUDY RECORD  (JAN – MAY 2026)", 10, RED, "start", "m", "800", 'letter-spacing="1.2"')}
<line x1="484" y1="88" x2="966" y2="88" stroke="{INK}" stroke-width="1"/>
{"".join(log_rows)}
'''
    write("field-study-itms.svg", svg(W, H, body, "NMMC ITMS 4-Junction Field Survey Architectural Blueprint with animated traffic signals, ANPR camera cones, and vehicle flows", style, defs + extra_defs))


# ==============================================================================
# 8. SHEET 06: HYDROGRAPHIC CAREER SURVEY CHART
# ==============================================================================
def build_voyage_chart():
    W, H = 1000, 320
    defs, frame = drafting_sheet(W, H, "SHEET 06", "HYDROGRAPHIC SURVEY CHART  //  2022 – 2026", "5 CHARTED WAYPOINTS", "vc")
    contours = f'''
<g class="wave">
  <path d="M 16 250 Q 140 224 270 242 T 540 232 T 820 248 T 984 230" fill="none" stroke="{BLUE_LT}" stroke-width="0.95" opacity="0.65"/>
  <path d="M 16 268 Q 160 244 300 262 T 580 250 T 850 268 T 984 252" fill="none" stroke="{BLUE_LT}" stroke-width="0.85" opacity="0.5"/>
  <path d="M 16 284 Q 180 266 330 280 T 620 272 T 890 284 T 984 274" fill="none" stroke="{BLUE_LT}" stroke-width="0.7" opacity="0.38"/>
</g>
{txt(62, 266, "12m", 7.5, BLUE_LT)}{txt(214, 276, "18m", 7.5, BLUE_LT)}{txt(408, 262, "14m", 7.5, BLUE_LT)}
{txt(612, 278, "22m", 7.5, BLUE_LT)}{txt(776, 268, "16m", 7.5, BLUE_LT)}{txt(944, 262, "09m", 7.5, BLUE_LT)}
'''
    cx, cy = 918, 98
    rose = f'''
<g opacity="0.92">
  <g class="spinSlow">
    <circle cx="{cx}" cy="{cy}" r="32" fill="{PAPER}" stroke="{INK}" stroke-width="1" stroke-dasharray="6 4"/>
    <circle cx="{cx}" cy="{cy-32}" r="2" fill="{RED}"/>
  </g>
  <circle cx="{cx}" cy="{cy}" r="24" fill="none" stroke="{INK}" stroke-width="0.8"/>
  <polygon points="{cx},{cy-28} {cx+4.5},{cy} {cx},{cy+28} {cx-4.5},{cy}" fill="{INK}"/>
  <polygon points="{cx-28},{cy} {cx},{cy-4.5} {cx+28},{cy} {cx},{cy+4.5}" fill="{BLUE}"/>
  <g class="sway">
    <polygon points="{cx},{cy-26} {cx+3.2},{cy} {cx-3.2},{cy}" fill="{RED}"/>
  </g>
  <circle cx="{cx}" cy="{cy}" r="3.2" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>
  {txt(cx, cy-36, "N", 9, RED, "middle")}
</g>
'''
    ports = [
        (106, 200, "2022–26",     "RAIT, Navi Mumbai",  "B.Tech Computer Eng",    False),
        (296, 128, "MAR 2024",    "Blender Instructor", "2-Day Workshop (50–80)", False),
        (486, 202, "2024–25",     "THE Wall",           "Jr. Designer Head",      False),
        (676, 128, "JAN–MAY '26", "Tata × Honeycomb",   "ITMS 4-Junction Survey", False),
        (864, 198, "ACTIVE",      "Open Harbor",        "Freelance 3D · SWE / AI", True),
    ]
    route = "M 106 200 C 180 200, 220 128, 296 128 C 372 128, 410 202, 486 202 C 562 202, 600 128, 676 128 C 752 128, 790 198, 864 198"
    port_svg = []
    for idx, (x, y, yr, name, sub, active) in enumerate(ports, 1):
        col = RED if active else INK
        if active:
            port_svg.append(
                f'<circle cx="{x}" cy="{y}" r="14" fill="none" stroke="{RED}" stroke-width="1.3" class="sonar"/>'
                f'<circle cx="{x}" cy="{y}" r="14" fill="none" stroke="{RED}" stroke-width="1" class="sonar2"/>'
                f'<rect x="{x-38}" y="{y-45}" width="76" height="17" fill="{RED}"/>'
                + txt(x, y - 33.5, "▶ CURRENT", 8.5, PAPER, "middle")
            )
        else:
            port_svg.append(txt(x, y - 22, yr, 9.5, RED if idx == 4 else BLUE, "middle"))
        port_svg.append(
            f'<circle cx="{x}" cy="{y}" r="11" fill="{PAPER}" stroke="{col}" stroke-width="2"/>'
            + txt(x, y + 3.5, f"0{idx}", 9, col, "middle")
            + txt(x, y + 29, name, 13.5, INK, "middle", "f", "700")
            + txt(x, y + 45, sub, 11, BLUE, "middle", "s", "500")
        )
    style = (
        ".course{animation:cs 2.8s linear infinite}@keyframes cs{to{stroke-dashoffset:-24}}"
        ".spinSlow{animation:sp 40s linear infinite;transform-origin:918px 98px}@keyframes sp{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
        ".sway{animation:sw 5.5s ease-in-out infinite;transform-origin:918px 98px}@keyframes sw{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}"
        ".wave{animation:wv 7s ease-in-out infinite}@keyframes wv{0%,100%{transform:translateX(-6px)}50%{transform:translateX(8px)}}"
        ".sonar{animation:sn 3s cubic-bezier(.2,.7,.3,1) infinite;transform-origin:864px 198px}"
        ".sonar2{animation:sn 3s 1.5s cubic-bezier(.2,.7,.3,1) infinite;transform-origin:864px 198px}"
        "@keyframes sn{0%{transform:scale(.8);opacity:.85}100%{transform:scale(2.1);opacity:0}}"
    )
    body = f'''
{frame}
{contours}
{rose}
<path d="{route}" fill="none" stroke="{PAPER2}" stroke-width="7" stroke-linecap="round"/>
<path d="{route}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 6" class="course"/>
<circle r="4.5" fill="{RED}" stroke="{PAPER}" stroke-width="1.6">
  <animateMotion dur="14s" repeatCount="indefinite" path="{route}" calcMode="spline" keyTimes="0;1" keySplines="0.35 0 0.65 1"/>
</circle>
{"".join(port_svg)}
'''
    write("voyage-chart.svg", svg(W, H, body, "Animated hydrographic career survey chart from RAIT to Open Harbor", style, defs))


# ==============================================================================
# 9. SHEET 07: ENGRAVED INSTRUMENTS & VERIFIED CREDENTIALS
# ==============================================================================
def build_instruments():
    W, H = 1000, 386
    defs, frame = drafting_sheet(W, H, "SHEET 07", "DRAFTING INSTRUMENTS & VERIFIED CREDENTIALS", "20 TOOLS · 3 CERTS", "in")
    cols = [
        ("AI & DEEP LEARNING", ["PyTorch", "TensorFlow", "LangChain", "ChromaDB", "Hugging Face"]),
        ("BACKEND & DATA",     ["Python", "FastAPI", "PostgreSQL", "NumPy", "Pandas"]),
        ("WEB & TESTING",      ["Next.js", "React", "TypeScript", "JavaScript", "pytest"]),
        ("3D, CLOUD & NET",    ["Blender", "Three.js", "Docker", "AWS", "Cisco"]),
    ]
    parts = [frame]
    idx = 0
    for c_i, (head, items) in enumerate(cols):
        x0 = 16 + c_i * 242
        if c_i > 0:
            parts.append(f'<line x1="{x0}" y1="42" x2="{x0}" y2="278" stroke="{INK}" stroke-width="0.9"/>')
        parts.append(
            txt(x0 + 20, 68, head, 10, RED if c_i in (0, 3) else INK, "start", "m", "800", 'letter-spacing="1.1"')
            + f'<line x1="{x0 + 20}" y1="78" x2="{x0 + 222}" y2="78" stroke="{INK}" stroke-width="0.8"/>'
        )
        for r_i, name in enumerate(items):
            y = 108 + r_i * 38
            d = ICON_PATHS[name]
            code = f"I-{idx+1:02d}"
            parts.append(
                f'<g class="fadeIn" style="animation-delay:{idx*0.04:.2f}s">'
                f'<g transform="translate({x0 + 20} {y - 14}) scale(0.84)"><path d="{d}" fill="{INK}"/></g>'
                + txt(x0 + 48, y, name, 13, INK, "start", "s", "600")
                + txt(x0 + 222, y - 1, code, 8, BLUE_LT, "end", "m", "600")
                + "</g>"
            )
            idx += 1

    certs = [
        (34,  "CERT 01 · CLOUD",   "AWS Academy Graduate", "Cloud Architecting"),
        (356, "CERT 02 · ML",      "Alteryx Certified",    "Machine Learning Fundamentals"),
        (678, "CERT 03 · NETWORK", "Cisco Networking",     "Intro to Cybersecurity (Credly)"),
    ]
    parts.append(f'<line x1="16" y1="278" x2="{W-16}" y2="278" stroke="{INK}" stroke-width="1.2"/>')
    for i, (x, tag, title, sub) in enumerate(certs):
        parts.append(
            f'<g class="certB" style="animation-delay:{i*0.6:.1f}s">'
            f'<rect x="{x}" y="292" width="288" height="64" fill="{PAPER2}" stroke="{RED}" stroke-width="1.2"/>'
            f'<rect x="{x+4}" y="296" width="280" height="56" fill="none" stroke="{RED}" stroke-width="0.55" stroke-dasharray="3 2"/>'
            + txt(x + 14, 312, tag, 8.5, RED, "start", "m", "800", 'letter-spacing="1"')
            + txt(x + 14, 329, title, 13, INK, "start", "f", "700")
            + txt(x + 14, 346, sub, 10.5, BLUE, "start", "s", "500")
            + "</g>"
        )
    style = (
        ".fadeIn{animation:fi .6s cubic-bezier(.22,1,.36,1) both}@keyframes fi{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}"
        ".certB{animation:cb 4.2s ease-in-out infinite}@keyframes cb{0%,100%{opacity:1}50%{opacity:.82}}"
    )
    write("instruments.svg", svg(W, H, "\n".join(parts), "Prussian blue instrument index of 20 tools and 3 verified credentials", style, defs))


# ==============================================================================
# 10. SHEET 08 (NEW!): COLLECTOR'S HARBOR STAMPS & MILESTONES
#     8 Perforated Vintage Postage-Style Archival Ink Stamps with Custom Emblems!
# ==============================================================================
def build_harbor_stamps():
    W, H = 1000, 358
    defs, frame = drafting_sheet(W, H, "SHEET 08", "COLLECTOR'S HARBOR STAMPS  //  MILESTONES & CREDITS", "8 VERIFIED SEALS", "hs")
    extra_defs = '''
  <linearGradient id="sheenGrad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
    <stop offset="50%" stop-color="#ffffff" stop-opacity="0.34"/>
    <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="stampClip"><rect x="16" y="42" width="968" height="300"/></clipPath>
'''

    stamps = [
        ("PHISH GUARD",  "SafeSurf DNN",   "WHOIS + SSL API",    RED,  -1.4, "M16 7l9 3.5v6c0 5.5-3.8 9.2-9 11-5.2-1.8-9-5.5-9-11v-6L16 7zm-3 10l2.2 2.2 4.5-4.8"),
        ("ARCHIVE RAG",  "PDF Retrieval",  "ChromaDB + HF",      TEAL,  1.2, "M7 8h18v16H7V8zm4 4h10M11 16h10M11 20h6"),
        ("ZERO LOCK-IN", "BYOK SaaS",      "114 Passing Tests",  INK,  -1.1, "M7 10h6v6H7v-6zm12 0h6v6h-6v-6zM13 13h6M16 16v7M12 23h8"),
        ("FROM SCRATCH", "GPT PyTorch",    "Causal Attention",   RED,   1.3, "M9 9h14v14H9V9zm4 4h6v6h-6v-6zM12 5v4M20 5v4M12 23v4M20 23v4"),
        ("3D MENTOR",    "DYPU Workshop",  "50–80 Students",     INK,   1.1, "M16 6l9 5v10l-9 5-9-5V11l9-5zm0 0v10m9-5l-9 5-9-5"),
        ("DESIGN LEAD",  "THE Wall",       "Jr. Designer Head",  RED,  -1.3, "M8 24L16 7l8 17H8zm4-5h8"),
        ("ITMS SURVEY",  "NMMC × Tata",    "4 Junctions Studied",TEAL,  1.0, "M12 25L15 7m5 18L17 7M16 11v3m0 4v3"),
        ("CLOUD & NET",  "3 Certs Earned", "AWS · Alteryx · Cisco",INK,-1.0, "M10 21h12a4.5 4.5 0 0 0 .8-8.9A6.2 6.2 0 0 0 10.2 11a5 5 0 0 0-.2 10z"),
    ]

    tiles = []
    for i, (title, l1, l2, col, rot, icon_d) in enumerate(stamps):
        c_i = i % 4
        r_i = i // 4
        cx = 140 + c_i * 240
        cy = 122 + r_i * 142
        # Perforation dots along top & bottom edges of each postage stamp
        perfs = []
        for px in range(-96, 102, 16):
            perfs.append(f'<circle cx="{px}" cy="-56" r="3" fill="{PAPER}"/>')
            perfs.append(f'<circle cx="{px}" cy="56" r="3" fill="{PAPER}"/>')
        for py in range(-44, 48, 16):
            perfs.append(f'<circle cx="-106" cy="{py}" r="3" fill="{PAPER}"/>')
            perfs.append(f'<circle cx="106" cy="{py}" r="3" fill="{PAPER}"/>')

        tiles.append(
            f'<g transform="translate({cx} {cy}) rotate({rot})" class="pop" style="animation-delay:{i*0.08:.2f}s">'
            f'<rect x="-106" y="-56" width="212" height="112" fill="{PAPER2}" stroke="{col}" stroke-width="1.3"/>'
            f'{"".join(perfs)}'
            f'<rect x="-98" y="-48" width="196" height="96" fill="{PAPER}" stroke="{col}" stroke-width="0.9" stroke-dasharray="3 2"/>'
            # Circular Engraved Emblem Box on Left
            f'<circle cx="-62" cy="-4" r="24" fill="{PAPER2}" stroke="{col}" stroke-width="1.3"/>'
            f'<g transform="translate(-78 -20)"><path d="{icon_d}" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></g>'
            + txt(-28, -16, title, 10.5, col, "start", "m", "800", 'letter-spacing="0.8"')
            + txt(-28, 4,   l1,    13,   INK, "start", "f", "700")
            + txt(-28, 22,  l2,    10,   BLUE,"start", "s", "500")
            + txt(90,  40,  f"NO. 0{i+1}", 7.5, BLUE_LT, "end")
            + "</g>"
        )

    style = (
        ".pop{animation:pp .55s cubic-bezier(.22,1,.36,1) both}@keyframes pp{from{opacity:0}to{opacity:1}}"
        ".sheen{animation:sh 6.5s 1.5s linear infinite}@keyframes sh{from{transform:translateX(-240px)}to{transform:translateX(1240px)}}"
    )
    body = f'''
{frame}
{"".join(tiles)}
<g clip-path="url(#stampClip)">
  <rect x="0" y="42" width="180" height="300" fill="url(#sheenGrad)" class="sheen"/>
</g>
'''
    write("achievements-stamps.svg", svg(W, H, body, "Collector's Harbor Stamps featuring 8 perforated vintage archival milestone seals", style, defs + extra_defs))


# ==============================================================================
# 11. SHEET 09: THE DRAFTING COMPASS
# ==============================================================================
def build_principles_compass():
    W, H = 1000, 352
    cx, cy = 500, 196
    defs, frame = drafting_sheet(W, H, "SHEET 09", "THE DRAFTING COMPASS  //  HOW I ENGINEER & DIRECT", "4 CARDINAL RULES", "pc")

    ticks = []
    for deg in range(0, 360, 10):
        rad = math.radians(deg)
        r1 = 91 if deg % 30 == 0 else 96
        r2 = 103
        ticks.append(
            f'<line x1="{cx + r1*math.cos(rad):.1f}" y1="{cy + r1*math.sin(rad):.1f}" '
            f'x2="{cx + r2*math.cos(rad):.1f}" y2="{cy + r2*math.sin(rad):.1f}" '
            f'stroke="{RED if deg % 90 == 0 else INK}" stroke-width="{1.6 if deg % 30 == 0 else 0.8}"/>'
        )
    style = (
        ".dial{animation:sp 54s linear infinite;transform-origin:500px 196px}"
        ".innerDial{animation:spr 38s linear infinite;transform-origin:500px 196px}"
        "@keyframes sp{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
        "@keyframes spr{from{transform:rotate(360deg)}to{transform:rotate(0deg)}}"
        ".needle{animation:nd 6s ease-in-out infinite;transform-origin:500px 196px}@keyframes nd{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(6deg)}}"
        ".flow{animation:fw 2.2s linear infinite}@keyframes fw{from{stroke-dashoffset:18}to{stroke-dashoffset:0}}"
    )
    body = f'''
{frame}
<circle cx="{cx}" cy="{cy}" r="106" fill="{PAPER2}" stroke="{INK}" stroke-width="1.4"/>
<g class="dial">{"".join(ticks)}</g>
<g class="innerDial">
  <circle cx="{cx}" cy="{cy}" r="74" fill="none" stroke="{BLUE}" stroke-width="0.9" stroke-dasharray="6 4"/>
</g>
<polygon points="{cx-48},{cy-48} {cx},{cy-13} {cx+48},{cy+48} {cx},{cy+13}" fill="url(#hatch_pc)" stroke="{BLUE}" stroke-width="0.8"/>
<polygon points="{cx+48},{cy-48} {cx+13},{cy} {cx-48},{cy+48} {cx-13},{cy}" fill="url(#hatch_pc)" stroke="{BLUE}" stroke-width="0.8"/>
<polygon points="{cx},{cy-82} {cx+12},{cy} {cx},{cy+82} {cx-12},{cy}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>
<polygon points="{cx-82},{cy} {cx},{cy-12} {cx+82},{cy} {cx},{cy+12}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>
<g class="needle">
  <polygon points="{cx},{cy-76} {cx+6.5},{cy} {cx-6.5},{cy}" fill="{RED}"/>
  <polygon points="{cx},{cy+76} {cx+6.5},{cy} {cx-6.5},{cy}" fill="{INK}"/>
</g>
<circle cx="{cx}" cy="{cy}" r="6.5" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>
{txt(cx, cy-113, "N · 000°", 9.5, RED, "middle")}
{txt(cx, cy+125, "S · 180°", 9.5, INK, "middle")}
{txt(cx-126, cy+4, "270° W", 9, INK, "middle")}
{txt(cx+126, cy+4, "E 090°", 9, INK, "middle")}

<path d="M 332 120 L 392 120 L 424 144" fill="none" stroke="{RED}" stroke-width="1.2" stroke-dasharray="5 4" class="flow"/>
<line x1="36" y1="86" x2="36" y2="158" stroke="{RED}" stroke-width="2.5"/>
{txt(50, 104, "N  ·  BUILD THE LAYER BELOW", 10, RED, "start", "m", "800", 'letter-spacing="1"')}
{txt(50, 125, "Write transformers & training loops", 13, INK, "start", "f", "700")}
{txt(50, 143, "from scratch in PyTorch before wrapping APIs.", 11.5, BLUE, "start", "s", "400")}

<path d="M 332 266 L 392 266 L 424 244" fill="none" stroke="{INK}" stroke-width="1.2" stroke-dasharray="5 4" class="flow"/>
<line x1="36" y1="228" x2="36" y2="300" stroke="{INK}" stroke-width="2.5"/>
{txt(50, 246, "W  ·  CODE MEETS 3D CRAFT", 10, INK, "start", "m", "800", 'letter-spacing="1"')}
{txt(50, 267, "Clean architecture makes systems work;", 13, INK, "start", "f", "700")}
{txt(50, 285, "Blender craft & UI make them memorable.", 11.5, BLUE, "start", "s", "400")}

<path d="M 668 120 L 608 120 L 576 144" fill="none" stroke="{INK}" stroke-width="1.2" stroke-dasharray="5 4" class="flow"/>
<line x1="964" y1="86" x2="964" y2="158" stroke="{INK}" stroke-width="2.5"/>
{txt(950, 104, "E  ·  AUDIT BEFORE RUNNING", 10, INK, "end", "m", "800", 'letter-spacing="1"')}
{txt(950, 125, "Inspect third-party repos & scripts", 13, INK, "end", "f", "700")}
{txt(950, 143, "for hidden risks prior to execution.", 11.5, BLUE, "end", "s", "400")}

<path d="M 668 266 L 608 266 L 576 244" fill="none" stroke="{RED}" stroke-width="1.2" stroke-dasharray="5 4" class="flow"/>
<line x1="964" y1="228" x2="964" y2="300" stroke="{RED}" stroke-width="2.5"/>
{txt(950, 246, "S  ·  ZERO VENDOR LOCK-IN", 10, RED, "end", "m", "800", 'letter-spacing="1"')}
{txt(950, 267, "Design BYOK multi-provider LLM routers", 13, INK, "end", "f", "700")}
{txt(950, 285, "so models swap cleanly without rewrites.", 11.5, BLUE, "end", "s", "400")}
'''
    write("principles-compass.svg", svg(W, H, body, "Animated Drafting Compass showing Sujal Phapale's four cardinal engineering principles", style, defs))


# ==============================================================================
# 12. COLOPHON FOOTER
# ==============================================================================
def build_colophon():
    W, H = 1000, 130
    defs = paper_defs("co")
    style = (
        ".beam{animation:bm 3.6s ease-in-out infinite}@keyframes bm{0%,100%{opacity:.92}50%{opacity:.22}}"
        ".ring{animation:sp 34s linear infinite;transform-origin:920px 62px}@keyframes sp{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
        ".pulse{animation:pl 2.4s ease-in-out infinite}@keyframes pl{0%,100%{opacity:1}50%{opacity:.3}}"
    )
    body = f'''
<rect width="{W}" height="{H}" rx="3" fill="url(#pg_co)"/>
<rect x="8" y="8" width="{W-16}" height="{H-16}" fill="none" stroke="{INK}" stroke-width="1.6"/>
<rect x="14" y="14" width="{W-28}" height="{H-28}" fill="none" stroke="{INK}" stroke-width="0.75"/>
<circle cx="11" cy="11" r="1.3" fill="{RED}"/><circle cx="{W-11}" cy="11" r="1.3" fill="{RED}"/>
<circle cx="11" cy="{H-11}" r="1.3" fill="{RED}"/><circle cx="{W-11}" cy="{H-11}" r="1.3" fill="{RED}"/>

<g class="ring">
  <circle cx="920" cy="62" r="32" fill="none" stroke="{BLUE_LT}" stroke-width="0.9" stroke-dasharray="6 4"/>
</g>
<g transform="translate(888 22)">
  <g class="beam">
    <line x1="0"  y1="21" x2="22" y2="26" stroke="{RED}" stroke-width="1.1"/>
    <line x1="-2" y1="28" x2="22" y2="28" stroke="{RED}" stroke-width="1.3"/>
    <line x1="0"  y1="35" x2="22" y2="30" stroke="{RED}" stroke-width="1.1"/>
    <line x1="42" y1="26" x2="64" y2="21" stroke="{RED}" stroke-width="1.1"/>
    <line x1="42" y1="28" x2="66" y2="28" stroke="{RED}" stroke-width="1.3"/>
    <line x1="42" y1="30" x2="64" y2="35" stroke="{RED}" stroke-width="1.1"/>
  </g>
  <polygon points="24,36 40,36 45,70 19,70" fill="{PAPER2}" stroke="{INK}" stroke-width="1.4"/>
  <rect x="26" y="22" width="12" height="14" fill="none" stroke="{INK}" stroke-width="1.3"/>
  <circle cx="32" cy="29" r="3.8" fill="{RED}" class="pulse"/>
  <path d="M 24 22 Q 32 13 40 22 Z" fill="{INK}"/>
  <line x1="12" y1="70" x2="52" y2="70" stroke="{INK}" stroke-width="1.5"/>
</g>

{txt(34, 42, "COLOPHON  //  NAUTICAL BLUEPRINT ZINE · EDITION 02", 10, RED, "start", "m", "700", 'letter-spacing="1.5"')}
{txt(34, 76, "Let's build something worth navigating to.", 26, INK, "start", "f", "700")}
{txt(34, 102, "CLICK TO EMAIL SUJALPHAPALE95@GMAIL.COM  ·  OPEN TO ENTRY-LEVEL SWE & AI ROLES", 10.5, BLUE, "start", "m", "600", 'letter-spacing="0.8"')}
'''
    write("colophon.svg", svg(W, H, body, "Animated Colophon — click to email sujalphapale95@gmail.com", style, defs))


if __name__ == "__main__":
    build_hero_animated()
    build_title_block()
    build_action_stamp("btn-email.svg",     "DIRECT",  "Email Me",     "sujalphapale95@gmail.com", RED)
    build_action_stamp("btn-linkedin.svg",  "NETWORK", "LinkedIn",     "in/sujal-phapale",         INK)
    build_action_stamp("btn-instagram.svg", "3D WORK", "Instagram",    "@sujal.phapale",           RED)
    build_action_stamp("btn-repos.svg",     "ARCHIVE", "Repositories", "all public repos",         INK)
    build_divider()
    build_cross_section()
    build_spec_plates()
    build_system_blueprint()
    build_blender_atelier()
    build_itms_survey()
    build_voyage_chart()
    build_instruments()
    build_harbor_stamps()
    build_principles_compass()
    build_colophon()
    print("Built", len([f for f in os.listdir(OUT) if f.endswith('.svg')]), "v2 animated SVGs in", OUT)
