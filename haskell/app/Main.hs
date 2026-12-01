{-# LANGUAGE ExistentialQuantification #-}

module Main (main) where

import Control.Monad (when)
import qualified Day01
import qualified Day02
import qualified Day03
import qualified Day04
import qualified Day05
import qualified Day06
import qualified Day07
import qualified Day08
import qualified Day09
import qualified Day10
import qualified Day11
import qualified Day12
import qualified Day13
import qualified Day14
import System.Environment (getArgs)
import System.Exit (die)
import Text.Read (readMaybe)

data Day = forall parsed. Day
  (String -> parsed)
  (parsed -> String)
  (parsed -> String)

main :: IO ()
main = do
  args <- getArgs
  case args of
    [dayArg, partArg, mode] -> run dayArg partArg mode
    _ -> die "Usage: cabal run aoc -- DAY PART MODE (PART: 1|2, MODE: test|solve)"

run :: String -> String -> String -> IO ()
run dayArg partArg mode = do
  day <-
    maybe
      (die "DAY must be a number from 1 to 14")
      pure
      (readMaybe dayArg :: Maybe Int)
  part <-
    maybe
      (die "PART must be 1 or 2")
      pure
      (readMaybe partArg :: Maybe Int)

  when (day < 1 || day > 14) $ die "Day must be between 1 and 14"
  when (part /= 1 && part /= 2) $ die "Part must be 1 or 2"
  when (mode /= "test" && mode /= "solve") $ die "Mode must be test or solve"

  let directory = "day_" ++ show day
      inputName = if mode == "test" then "test.txt" else directory ++ ".txt"
      inputPath = directory ++ "/" ++ inputName
  dayDefinition <-
    maybe
      (die ("No solution registered for day " ++ show day))
      pure
      (daySolvers day)
  input <- readFile inputPath
  putStrLn (runSolver part dayDefinition input)

runSolver :: Int -> Day -> String -> String
runSolver part (Day parse part1 part2) input =
  let parsedInput = parse input
      solver = if part == 1 then part1 else part2
   in solver parsedInput

daySolvers :: Int -> Maybe Day
daySolvers day =
  case day of
    1 -> Just (Day Day01.parse Day01.part1 Day01.part2)
    2 -> Just (Day Day02.parse Day02.part1 Day02.part2)
    3 -> Just (Day Day03.parse Day03.part1 Day03.part2)
    4 -> Just (Day Day04.parse Day04.part1 Day04.part2)
    5 -> Just (Day Day05.parse Day05.part1 Day05.part2)
    6 -> Just (Day Day06.parse Day06.part1 Day06.part2)
    7 -> Just (Day Day07.parse Day07.part1 Day07.part2)
    8 -> Just (Day Day08.parse Day08.part1 Day08.part2)
    9 -> Just (Day Day09.parse Day09.part1 Day09.part2)
    10 -> Just (Day Day10.parse Day10.part1 Day10.part2)
    11 -> Just (Day Day11.parse Day11.part1 Day11.part2)
    12 -> Just (Day Day12.parse Day12.part1 Day12.part2)
    13 -> Just (Day Day13.parse Day13.part1 Day13.part2)
    14 -> Just (Day Day14.parse Day14.part1 Day14.part2)
    _ -> Nothing
